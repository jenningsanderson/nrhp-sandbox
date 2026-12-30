import assert from 'node:assert/strict';
import { modelsFromRows } from '../src/geoparquet/catalog.ts';
import { GeoParquetClient, GeoParquetSet, selectRowGroups } from '../src/geoparquet/client.ts';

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

const file = (rows, total, fail) => ({ url: `https://example.invalid/${total}.parquet`, footerReads: 1,
  queryCatalog: async () => { if (fail) throw new Error('403'); return rows; },
  queryViewport: async () => ({ rows, stats: { rowGroupsTotal: total, rowGroupsSelected: [0],
    rowGroupsFetched: [0], cacheHits: 1, rows: rows.length } }) });
const set = files => Object.assign(new GeoParquetSet([]), { clients: files });
const states = set([file(['mt'], 3), file(['or'], 2)]);
assert.deepEqual(await states.queryCatalog(), ['mt', 'or']);
const view = await states.queryViewport({});
assert.deepEqual(view.rows, ['mt', 'or']);
assert.deepEqual(view.stats, { footerReads: 2, rowGroupsTotal: 5, rowGroupsSelected: [0, 3],
  rowGroupsFetched: [0, 3], cacheHits: 2, rows: 2 });
const logError = console.error; console.error = () => {};
try {
  const partial = set([file(['mt'], 3), file([], 2, true)]);
  assert.deepEqual(await partial.queryCatalog(), ['mt'], 'one missing state must not hide the others');
  assert.deepEqual(partial.failed, ['https://example.invalid/2.parquet']);
  // Each file is handed over as it arrives, without waiting for a slower one.
  let finish; const slow = { ...file(['or'], 2), queryCatalog: () => new Promise(resolve => { finish = resolve; }) };
  const seen = []; const all = set([slow, file(['mt'], 3)]).queryCatalog(rows => seen.push(...rows));
  await new Promise(resolve => setTimeout(resolve));
  assert.deepEqual(seen, ['mt']);
  finish(['or']); assert.deepEqual(await all, ['or', 'mt']); assert.deepEqual(seen, ['mt', 'or']);
  await assert.rejects(set([file([], 2, true)]).queryCatalog(), /403/);
} finally { console.error = logError; }
console.log('Catalog and row-group selection checks passed');
