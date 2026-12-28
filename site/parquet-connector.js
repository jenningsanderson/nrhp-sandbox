// NRHP GeoParquet range-request connector.
// Protocol: pipeline/PUBLISHING.md
// Flow: HEAD/Range footer -> hyparquet metadata -> row groups whose bbox
// covering statistics intersect viewport -> range-fetch only those row-group
// column chunks (model_blob etc.) -> rows -> caller renders glTF blobs.
// Requires a server honoring HTTP Range. Default: Jennings S3 bucket
// s3://yetigeolabs-usw2/nrhp/ (us-west-2). NOTE 2026-12-28: public HEAD
// on latest.parquet returned 403 — bucket policy/CORS not yet public;
// connector will work once public-read on nrhp/* is enabled.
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
  'https://yetigeolabs-usw2.s3.us-west-2.amazonaws.com/nrhp/latest.parquet';

export class NrhpParquetConnector {
  constructor(url = DEFAULT_PARQUET_URL) { this.url = url; this.metadata = null; this.file = null; }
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
      const part = await parquetReadObjects({
        file: this.file, metadata: this.metadata, compressors,
        rowStart: starts[gi], rowEnd: starts[gi] + Number(rg.num_rows),
        columns: ['gers_id','nrhp_refs','name','state','county','city','status',
                  'publishable','lon','lat','height_m','bbox','model_blob',
                  'model_format','model_sha256'],
      });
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
