import assert from 'node:assert/strict';
import { modelsFromRows } from '../src/geoparquet/catalog.ts';
import { GeoParquetClient, GeoParquetSet, publishedFiles, rowsInView, selectRowGroups } from '../src/geoparquet/client.ts';

const row = { gers_id: 'g1', state: 'montana', publishable: true, lon: -112, lat: 46,
  name: 'Building', nrhp_refs: ['1', '2'], model_format: 'gltf', model_bytes: 100, model_blob: new Uint8Array([1]),
  materials_json: '{"text":"source"}', provenance_json: '{"gaps":["missing detail"]}' };
const models = modelsFromRows([row, { ...row, state: 'oregon', gers_id: 'g2' },
  { ...row, gers_id: 'g3', publishable: false },
  { ...row, gers_id: 'g4', model_blob: undefined },   // catalog queries don't fetch blobs
  { ...row, gers_id: 'g5', model_format: undefined }]);
assert.deepEqual(models.map(m => m.gers), ['g1', 'g2', 'g4']);
assert.equal(models[0].ref, '1');
assert.equal(models[0].materials.text, 'source');
assert.deepEqual(models[0].gaps, ['missing detail']);
assert.equal(modelsFromRows([{ ...row, nrhp_refs: [] }])[0].ref, 'g1');

const column = (path, min, max) => ({
  meta_data: { path_in_schema: ['bbox', path], statistics: { min_value: min, max_value: max } },
});
const metadata = { row_groups: [
  { columns: [column('xmin', 1, 1), column('xmax', 2, 2),
    column('ymin', 1, 1), column('ymax', 2, 2)] },
  { columns: [column('xmin', 1, 1)] },
] };
assert.deepEqual(selectRowGroups(metadata, { xmin: 10, ymin: 10, xmax: 11, ymax: 11 }), [1]);
const originalFetch = globalThis.fetch;
let attempts = 0;
globalThis.fetch = async () => { attempts++; throw new Error('offline'); };
const client = new GeoParquetClient('https://example.invalid/data.parquet');
try {
  await assert.rejects(client.init(), /offline/);
  await assert.rejects(client.init(), /offline/);
  assert.equal(attempts, 2, 'failed initialization must be retryable');
} finally {
  globalThis.fetch = originalFetch;
}

// With a building list, the map opens from it alone, and reads the file only for buildings in view.
const urls = []; let listStatus = 200;
globalThis.fetch = async url => { urls.push(String(url));
  if (!String(url).endsWith('.json')) throw new Error('read the file');
  return new Response(JSON.stringify({ url: 'https://example.invalid/mt/v1.parquet', bytes: 9, footerBytes: 9,
    buildings: [row, { ...row, gers_id: 'g3', publishable: false }] }), { status: listStatus }); };
try {
  const listed = new GeoParquetClient('https://example.invalid/mt/latest.parquet');
  assert.deepEqual((await listed.queryCatalog()).map(r => r.gers_id), ['g1']);
  assert.deepEqual((await listed.queryViewport({ xmin: -111, xmax: -110, ymin: 46, ymax: 47 })).rows, []);
  assert.deepEqual(urls, ['https://example.invalid/mt/latest-buildings.json']);
  await assert.rejects(listed.queryViewport({ xmin: -113, xmax: -111, ymin: 45, ymax: 47 }), /read the file/);
  assert.equal(listed.footerReads, 1);
  // A state published before lists existed still works, from the file itself.
  listStatus = 403;
  await assert.rejects(new GeoParquetClient('https://example.invalid/or/latest.parquet').queryCatalog(), /read the file/);
  assert.equal(urls.at(-1), 'https://example.invalid/or/latest.parquet');
} finally { globalThis.fetch = originalFetch; }
assert.deepEqual(rowsInView([{ lon: 1, lat: 1 }, { lon: 5, lat: 5 }, { lon: 2, lat: 2 }],
  { xmin: 0, ymin: 0, xmax: 2, ymax: 2 }), [0, 2]);

// The map shows whichever states have been published.
const published = async response => { globalThis.fetch = response;
  try { return (await publishedFiles()).map(url => url.split('/').at(-2)); } finally { globalThis.fetch = originalFetch; } };
assert.deepEqual(await published(async () => Response.json({ states: ['montana', 'nevada'] })), ['montana', 'nevada']);
const fallback = ['montana', 'oregon', 'washington', 'wyoming'];
assert.deepEqual(await published(async () => new Response('', { status: 403 })), fallback);
assert.deepEqual(await published(async () => { throw new Error('offline'); }), fallback);

const file = (rows, total, fail) => ({ url: `https://example.invalid/${total}.parquet`, footerReads: 1,
  queryCatalog: async () => { if (fail) throw new Error('403'); return rows; },
  queryViewport: async () => ({ rows, stats: { rowGroupsTotal: total, rowGroupsSelected: [0],
    rowGroupsFetched: [0], cacheHits: 1, rows: rows.length } }) });
const set = async files => { const s = new GeoParquetSet([]); await s.ready; s.clients = files; return s; };
const states = await set([file(['mt'], 3), file(['or'], 2)]);
assert.deepEqual(await states.queryCatalog(), ['mt', 'or']);
const view = await states.queryViewport({});
assert.deepEqual(view.rows, ['mt', 'or']);
assert.deepEqual(view.stats, { footerReads: 2, rowGroupsTotal: 5, rowGroupsSelected: [0, 3],
  rowGroupsFetched: [0, 3], cacheHits: 2, rows: 2 });
const logError = console.error; console.error = () => {};
try {
  const partial = await set([file(['mt'], 3), file([], 2, true)]);
  assert.deepEqual(await partial.queryCatalog(), ['mt'], 'one missing state must not hide the others');
  assert.deepEqual(partial.failed, ['https://example.invalid/2.parquet']);
  // Each file is handed over as it arrives, without waiting for a slower one.
  let finish; const slow = { ...file(['or'], 2), queryCatalog: () => new Promise(resolve => { finish = resolve; }) };
  const seen = []; const all = (await set([slow, file(['mt'], 3)])).queryCatalog(rows => seen.push(...rows));
  await new Promise(resolve => setTimeout(resolve));
  assert.deepEqual(seen, ['mt']);
  finish(['or']); assert.deepEqual(await all, ['or', 'mt']); assert.deepEqual(seen, ['mt', 'or']);
  await assert.rejects((await set([file([], 2, true)])).queryCatalog(), /403/);
} finally { console.error = logError; }
console.log('Catalog and row-group selection checks passed');
