// NRHP GeoParquet range-request connector.
// Protocol: pipeline/PUBLISHING.md
// Flow: HEAD/Range footer -> hyparquet metadata -> row groups whose bbox
// covering statistics intersect viewport -> range-fetch only those row-group
// column chunks (model_blob etc.) -> rows -> caller renders glTF blobs.
// Requires a server honoring HTTP Range. Default: latest.parquet in
// s3://yetigeolabs-nrhp-usw2 (us-west-2), written by pipeline/publish_s3.py.
// Change the host to nrhp.yetigeolabs.com once CloudFront is on.
import { parquetMetadataAsync, parquetReadObjects } from 'hyparquet';
import { compressors } from 'hyparquet-compressors';

export function rowGroupBbox(metadata, rgIndex) {
  const rg = metadata.row_groups[rgIndex];
  const out = {};
  for (const col of rg.columns) {
    const path = col.meta_data.path_in_schema.join('.');
    const s = col.meta_data.statistics;
    if (!s) continue;
    if (path === 'bbox.xmin') out.xmin = s.min_value ?? s.min;
    if (path === 'bbox.xmax') out.xmax = s.max_value ?? s.max;
    if (path === 'bbox.ymin') out.ymin = s.min_value ?? s.min;
    if (path === 'bbox.ymax') out.ymax = s.max_value ?? s.max;
  }
  return out;
}

export function selectRowGroups(metadata, viewport) {
  // viewport {xmin,ymin,xmax,ymax} lon/lat. Conservative: include rg if its
  // bbox-covering extent intersects viewport; missing stats => include.
  const picked = [];
  metadata.row_groups.forEach((rg, i) => {
    const b = rowGroupBbox(metadata, i);
    if (b.xmin === undefined || (b.xmax >= viewport.xmin && b.xmin <= viewport.xmax &&
        b.ymax >= viewport.ymin && b.ymin <= viewport.ymax)) picked.push(i);
  });
  return picked;
}

export const DEFAULT_PARQUET_URL =
  'https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/latest.parquet';

export class NrhpParquetConnector {
  constructor(url = DEFAULT_PARQUET_URL) { this.url = url; this.metadata = null; this.file = null; this._rgCache = new Map(); }
  async open() {
    // asyncBufferFromUrl issues Range requests for footer/metadata only.
    const { asyncBufferFromUrl } = await import('hyparquet');
    this.file = await asyncBufferFromUrl({ url: this.url });
    this.metadata = await parquetMetadataAsync(this.file);
    return this.metadata;
  }
  async modelsInViewport(viewport, { publishableOnly = true } = {}) {
    if (!this.metadata) await this.open();
    const groups = selectRowGroups(this.metadata, viewport);
    const rows = [];
    let rowStart = 0;
    const starts = this.metadata.row_groups.map(rg => {
      const s = rowStart; rowStart += Number(rg.num_rows); return s;
    });
    for (const gi of groups) {
      const rg = this.metadata.row_groups[gi];
      if (this._rgCache.has(gi)) { var part = this._rgCache.get(gi); }
      else { var part = await parquetReadObjects({
        file: this.file, metadata: this.metadata, compressors,
        rowStart: starts[gi], rowEnd: starts[gi] + Number(rg.num_rows),
        columns: ['gers_id','nrhp_refs','name','state','county','city','address','status',
                  'publishable','lon','lat','height_m','bbox','model_blob',
                  'model_format','model_sha256','model_bytes','match_score',
                  'materials_json','provenance_json'],
      }); this._rgCache.set(gi, part); }
      for (const r of part) {
        if (publishableOnly && !r.publishable) continue;
        if (!r.model_blob) continue;
        const b = r.bbox;
        if (b && (b.xmax < viewport.xmin || b.xmin > viewport.xmax ||
                  b.ymax < viewport.ymin || b.ymin > viewport.ymax)) continue;
        rows.push(r);
      }
    }
    return { rows, rowGroupsFetched: groups,
             rowGroupsTotal: this.metadata.row_groups.length };
  }
}
// Caller: GLTFLoader.parse(row.model_blob.buffer) -> three.js scene in
// MapLibre custom layer, positioned at row.lon/lat, scale height_m.
