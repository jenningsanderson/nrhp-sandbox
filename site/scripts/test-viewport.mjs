import assert from 'node:assert/strict';
import { ModelLayer } from '../src/components/ModelLayer.ts';

let zoom = 14;
let west = -112;
const map = {
  getZoom: () => zoom,
  getBounds: () => ({ getWest: () => west, getEast: () => west + 1,
    getSouth: () => 46, getNorth: () => 47 }),
  getCenter: () => ({ lng: west + 0.5, lat: 46.5 }),
  triggerRepaint() {},
};
const requests = [];
const client = { queryViewport: bbox => new Promise(resolve => requests.push({ bbox, resolve })) };
const updates = [];
const layer = new ModelLayer(map, client, () => {}, models => updates.push(models));
layer.pump = () => {};
const row = { gers_id: 'g1', nrhp_refs: ['ref'], state: 'oregon', publishable: true,
  lon: -111.5, lat: 46.5, model_format: 'gltf', model_blob: new Uint8Array([1]) };

const first = layer.refresh();
assert.deepEqual(requests[0].bbox, { xmin: -112, xmax: -111, ymin: 46, ymax: 47 });
west = -110;
const second = layer.refresh();
requests[1].resolve({ rows: [], stats: {} });
await second;
requests[0].resolve({ rows: [row], stats: {} });
await first;
assert.equal(layer.models.length, 0, 'stale viewport must not overwrite the current one');

west = -112;
const third = layer.refresh();
requests[2].resolve({ rows: [row], stats: {} });
await third;
assert.equal(layer.models[0].gers, 'g1');
assert.equal(layer.rows.get('g1'), row);
await layer.refresh();
assert.equal(requests.length, 3, 'unchanged viewport must not be fetched again');
zoom = 6;
await layer.refresh();
assert.equal(layer.models.length, 0);
assert.equal(layer.rows.size, 0);
assert.equal(updates.at(-1).length, 0);
console.log('Viewport loading checks passed');
