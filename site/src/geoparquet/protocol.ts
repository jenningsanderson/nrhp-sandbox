// MapLibre custom protocol: geoparquet://
//
//   geoparquet://viewport.geojson?bbox=xmin,ymin,xmax,ymax
//     -> GeoJSON FeatureCollection of model points (catalog columns only,
//        no blobs) for use as a MapLibre GeoJSON source.
//   geoparquet://viewport.json?bbox=xmin,ymin,xmax,ymax
//     -> JSON rows incl. provenance (no blob bytes; blobs stay in client
//        cache for ModelLayer via client.queryViewport).
//   geoparquet://tile/{z}/{x}/{y}.geojson
//     -> same as viewport.geojson for that tile's lon/lat bbox.
//
// The protocol owns one GeoParquetClient: footer read once at registration
// (init), row-group bbox stats cached, range requests only for row groups
// intersecting the requested bbox, column-pruned, deduped + cached.
import type maplibregl from 'maplibre-gl';
import { GeoParquetClient, DEFAULT_PARQUET_URL, type Bbox } from './client.ts';

export function tileBbox(z: number, x: number, y: number): Bbox {
  const n = 2 ** z;
  const lon = (tx: number) => (tx / n) * 360 - 180;
  const lat = (ty: number) => Math.atan(Math.sinh(Math.PI * (1 - (2 * ty) / n))) * 180 / Math.PI;
  return { xmin: lon(x), xmax: lon(x + 1), ymin: lat(y + 1), ymax: lat(y) };
}

export class GeoParquetProtocol {
  readonly client: GeoParquetClient;
  constructor(url = DEFAULT_PARQUET_URL) { this.client = new GeoParquetClient(url); }

  /** Kick off the one-time footer read; call at app init. */
  init() { return this.client.init(); }

  async handle(url: string): Promise<{ data: ArrayBuffer }> {
    const u = new URL(url.replace('geoparquet://', 'https://geoparquet.invalid/'));
    let bbox: Bbox;
    const tile = u.pathname.match(/\/tile\/(\d+)\/(\d+)\/(\d+)\.geojson$/);
    if (tile) bbox = tileBbox(+tile[1], +tile[2], +tile[3]);
    else {
      const [xmin, ymin, xmax, ymax] = (u.searchParams.get('bbox') ?? '').split(',').map(Number);
      if ([xmin, ymin, xmax, ymax].some(Number.isNaN)) throw new Error(`geoparquet: bad bbox in ${url}`);
      bbox = { xmin, ymin, xmax, ymax };
    }
    const { rows } = await this.client.queryViewport(bbox, { withModels: false });
    const payload = u.pathname.endsWith('.geojson')
      ? { type: 'FeatureCollection', features: rows.map(r => ({
          type: 'Feature',
          properties: { gers: r.gers_id, name: r.name, ref: r.nrhp_refs?.[0] },
          geometry: { type: 'Point', coordinates: [r.lon, r.lat] } })) }
      : rows.map(({ model_blob, ...rest }) => rest);
    return { data: new TextEncoder().encode(JSON.stringify(payload)).buffer as ArrayBuffer };
  }

  register(maplibre: typeof maplibregl) {
    try {
      maplibre.addProtocol('geoparquet', async params => this.handle(params.url));
    } catch { /* already registered (HMR) */ }
    void this.init(); // footer once, up front
    return this;
  }
}
