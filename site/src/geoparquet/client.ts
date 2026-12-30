// GeoParquet range-request client. The map opens from a small building list
// published beside each file; models are range-fetched from the file, a row
// group at a time, for the buildings in view. The footer is read once, when a
// file first has a building in view. Row groups + in-flight requests cached.
import { asyncBufferFromUrl, parquetMetadataAsync, parquetReadObjects } from 'hyparquet';
import { decompress } from 'fzstd';

const DATA = 'https://nrhp.yetigeolabs.com';
// Used only if states.json can't be read.
const FALLBACK_STATES = ['montana', 'oregon', 'washington', 'wyoming'];

/** One file per published state. publish-state-parquet keeps states.json up to date. */
export async function publishedFiles(): Promise<string[]> {
  const override = import.meta.env?.VITE_PARQUET_URL;
  if (override) return override.split(',');
  const states: string[] = await fetch(`${DATA}/states.json`)
    .then(async r => r.ok ? (await r.json()).states : FALLBACK_STATES)
    .catch(() => FALLBACK_STATES);
  return states.map(state => `${DATA}/${state}/latest.parquet`);
}

// build-state-parquet writes zstd. hyparquet itself handles uncompressed and snappy.
const compressors = { ZSTD: (input: Uint8Array) => decompress(input) };

export interface Bbox { xmin: number; ymin: number; xmax: number; ymax: number }
export interface NrhpRow {
  gers_id: string; nrhp_refs?: string[]; name?: string; state?: string;
  county?: string; city?: string; address?: string; status?: string;
  publishable?: boolean; lon: number; lat: number; height_m?: number;
  bbox?: Bbox; model_blob?: Uint8Array; model_format?: string;
  model_sha256?: string; model_bytes?: number; match_score?: number;
  materials_json?: string; provenance_json?: string;
  [k: string]: unknown;
}
/** <state>/latest-buildings.json, from publish-state-parquet. Buildings are in file order. */
export interface BuildingList { url: string; bytes: number; footerBytes: number; buildings: NrhpRow[] }
export interface QueryStats {
  footerReads: number; rowGroupsTotal: number; rowGroupsSelected: number[];
  rowGroupsFetched: number[]; cacheHits: number; rows: number;
}
export interface ViewportOptions {
  withModels?: boolean; limit?: number; center?: { lon: number; lat: number };
}
const MODEL_COLUMNS = ['gers_id','nrhp_refs','name','state','county','city','address',
  'status','publishable','lon','lat','height_m','bbox','model_blob','model_format',
  'model_sha256','model_bytes','materials_json']; // provenance/match stay in file, not fetched per viewport
const CATALOG_COLUMNS = MODEL_COLUMNS.filter(c => c !== 'model_blob');

type Metadata = Awaited<ReturnType<typeof parquetMetadataAsync>>;

export function rowGroupBbox(metadata: Metadata, i: number): Partial<Bbox> {
  const out: Record<string, number> = {};
  for (const col of metadata.row_groups[i].columns) {
    const path = col.meta_data!.path_in_schema.join('.');
    const s = col.meta_data!.statistics as { min_value?: number; max_value?: number; min?: number; max?: number } | undefined;
    if (!s) continue;
    if (path === 'bbox.xmin') out.xmin = s.min_value ?? s.min!;
    if (path === 'bbox.xmax') out.xmax = s.max_value ?? s.max!;
    if (path === 'bbox.ymin') out.ymin = s.min_value ?? s.min!;
    if (path === 'bbox.ymax') out.ymax = s.max_value ?? s.max!;
  }
  return out;
}
export function selectRowGroups(metadata: Metadata, v: Bbox): number[] {
  const picked: number[] = [];
  metadata.row_groups.forEach((_, i) => {
    const b = rowGroupBbox(metadata, i);
    if (b.xmin === undefined || b.xmax === undefined || b.ymin === undefined ||
        b.ymax === undefined || (b.xmax >= v.xmin && b.xmin <= v.xmax &&
        b.ymax >= v.ymin && b.ymin <= v.ymax)) picked.push(i);
  });
  return picked;
}

/** Positions of the rows whose point is in the viewport, or just outside it. */
export function rowsInView(rows: NrhpRow[], v: Bbox, margin = 0.0002): number[] {
  return rows.flatMap((r, i) => r.lon >= v.xmin - margin && r.lon <= v.xmax + margin &&
    r.lat >= v.ymin - margin && r.lat <= v.ymax + margin ? [i] : []);
}

export class GeoParquetClient {
  readonly url: string;
  metadata: Metadata | null = null;
  footerReads = 0;
  private file: Awaited<ReturnType<typeof asyncBufferFromUrl>> | null = null;
  private initPromise: Promise<Metadata> | null = null;      // dedup init
  private rgCache = new Map<string, NrhpRow[]>();            // `${cols}:${gi}`
  private inFlight = new Map<string, Promise<NrhpRow[]>>();  // dedup fetches
  private starts: number[] = [];
  private listPromise: Promise<BuildingList | null> | null = null;

  constructor(url: string) { this.url = url; }

  /** The building list, or null if this file has none (it then does without). */
  private list(): Promise<BuildingList | null> {
    if (!this.url.endsWith('/latest.parquet')) return Promise.resolve(null);
    this.listPromise ??= fetch(this.url.replace(/\.parquet$/, '-buildings.json'))
      .then(r => r.ok ? r.json() as Promise<BuildingList> : null)
      .catch(() => { this.listPromise = null; return null; });
    return this.listPromise;
  }

  /** Read footer/metadata exactly once; concurrent callers share promise. */
  init(): Promise<Metadata> {
    if (this.metadata) return Promise.resolve(this.metadata);
    this.initPromise ??= (async () => {
      const list = await this.list();
      this.footerReads++;
      this.file = await asyncBufferFromUrl({ url: list?.url ?? this.url, byteLength: list?.bytes });
      this.metadata = await parquetMetadataAsync(this.file, { initialFetchSize: list?.footerBytes });
      let s = 0;
      this.starts = this.metadata.row_groups.map(rg => { const v = s; s += Number(rg.num_rows); return v; });
      return this.metadata;
    })().catch(error => {
      this.initPromise = null;
      throw error;
    });
    return this.initPromise;
  }

  private fetchRowGroup(gi: number, columns: string[]): Promise<{ rows: NrhpRow[]; fetched: boolean }> {
    const key = `${columns.includes('model_blob') ? 'model' : 'catalog'}:${gi}`;
    const cached = this.rgCache.get(key) ??
      (key.startsWith('catalog:') ? this.rgCache.get('model:' + gi) : undefined);
    if (cached) return Promise.resolve({ rows: cached, fetched: false });
    let p = this.inFlight.get(key);
    if (!p) {
      const rg = this.metadata!.row_groups[gi];
      p = (parquetReadObjects({
        file: this.file!, metadata: this.metadata!, compressors,
        // utf8:false keeps plain BYTE_ARRAY (model_blob GLB, geometry) as
        // Uint8Array; hyparquet otherwise UTF-8-decodes every BYTE_ARRAY,
        // corrupting binary GLB. STRING logical columns still decode.
        utf8: false,
        rowStart: this.starts[gi], rowEnd: this.starts[gi] + Number(rg.num_rows),
        columns,
      }) as Promise<NrhpRow[]>).then(rows => rows.map(row => ({
        ...row, model_bytes: row.model_bytes == null ? undefined : Number(row.model_bytes),
      })));
      p.then(rows => { this.rgCache.set(key, rows); this.inFlight.delete(key); },
             () => this.inFlight.delete(key));
      this.inFlight.set(key, p);
    }
    return p.then(rows => ({ rows, fetched: true }));
  }

  /** Every building without its model, for the dots and search: from the
   *  building list, or else from the file's own columns (many more requests). */
  async queryCatalog(): Promise<NrhpRow[]> {
    const list = await this.list();
    if (list) return list.buildings.filter(r => r.publishable !== false);
    const metadata = await this.init();
    const parts = await Promise.all(metadata.row_groups.map((_, gi) =>
      this.fetchRowGroup(gi, CATALOG_COLUMNS).then(r => r.rows)));
    return parts.flat().filter(r => r.publishable !== false);
  }

  async queryViewport(viewport: Bbox, { withModels = true, limit = 0, center }: ViewportOptions = {}):
      Promise<{ rows: NrhpRow[]; stats: QueryStats }> {
    const list = await this.list();
    const inView = list && rowsInView(list.buildings, viewport);
    if (inView && !inView.length) return { rows: [], stats: { footerReads: this.footerReads,
      rowGroupsTotal: this.metadata?.row_groups.length ?? 0, rowGroupsSelected: [],
      rowGroupsFetched: [], cacheHits: 0, rows: 0 } };
    const metadata = await this.init();
    // A row group's bbox can span a whole state, so go by its buildings if we can.
    const selected = inView
      ? [...new Set(inView.map(row => this.starts.filter(start => start <= row).length - 1))]
      : selectRowGroups(metadata, viewport);
    const columns = withModels ? MODEL_COLUMNS : CATALOG_COLUMNS;
    const fetched: number[] = []; let cacheHits = 0; const rows: NrhpRow[] = [];
    // With a limit (map caps resident models at 40), fetch row groups
    // nearest the viewport centre first and stop once enough in-viewport
    // models are in hand -- dense Portland otherwise pulls every group.
    let ordered = selected;
    if (limit > 0 && center) {
      const dist = (gi: number) => { const b = rowGroupBbox(metadata, gi);
        const dx = Math.max((b.xmin ?? center.lon) - center.lon, 0, center.lon - (b.xmax ?? center.lon));
        const dy = Math.max((b.ymin ?? center.lat) - center.lat, 0, center.lat - (b.ymax ?? center.lat));
        return dx * dx + dy * dy; };
      ordered = [...selected].sort((a, b) => dist(a) - dist(b));
    }
    const parts: NrhpRow[][] = [];
    if (limit > 0) {
      let inView = 0;
      for (const gi of ordered) {
        const r = await this.fetchRowGroup(gi, columns);
        if (r.fetched) fetched.push(gi); else cacheHits++;
        parts.push(r.rows);
        inView += r.rows.filter(row => row.lon >= viewport.xmin && row.lon <= viewport.xmax &&
          row.lat >= viewport.ymin && row.lat <= viewport.ymax).length;
        if (inView >= limit) break;
      }
    } else {
      parts.push(...await Promise.all(selected.map(async gi => {
        const r = await this.fetchRowGroup(gi, columns);
        if (r.fetched) fetched.push(gi); else cacheHits++;
        return r.rows;
      })));
    }
    for (const part of parts) for (const r of part) {
      if (r.publishable === false) continue;               // manual-only published file
      if (withModels && !r.model_blob) continue;
      const b = r.bbox;
      if (b && (b.xmax < viewport.xmin || b.xmin > viewport.xmax ||
                b.ymax < viewport.ymin || b.ymin > viewport.ymax)) continue;
      rows.push(r);
    }
    return { rows, stats: { footerReads: this.footerReads,
      rowGroupsTotal: metadata.row_groups.length, rowGroupsSelected: selected,
      rowGroupsFetched: fetched.sort((a, b) => a - b), cacheHits, rows: rows.length } };
  }
}

/** Several GeoParquet files (one per state) queried as one. A file that can't
 *  be read is reported in `failed` and retried on the next query, so one
 *  missing state doesn't take down the others. */
export class GeoParquetSet {
  clients: GeoParquetClient[] = [];   // empty until the list of files is read
  failed: string[] = [];
  private ready: Promise<void>;

  constructor(urls: string[] | Promise<string[]> = publishedFiles()) {
    this.ready = Promise.resolve(urls).then(list => { this.clients = list.map(url => new GeoParquetClient(url)); });
  }

  get footerReads() { return this.clients.reduce((n, c) => n + c.footerReads, 0); }

  private async each<T>(run: (client: GeoParquetClient) => Promise<T>): Promise<T[]> {
    await this.ready;
    const results = await Promise.allSettled(this.clients.map(run));
    const ok: T[] = [], failed: string[] = []; let reason: unknown;
    results.forEach((r, i) => {
      if (r.status === 'fulfilled') { ok.push(r.value); return; }
      failed.push(this.clients[i].url); reason = r.reason;
      console.error(`Unable to read ${this.clients[i].url}`, r.reason);
    });
    this.failed = failed;
    if (!ok.length) throw reason;
    return ok;
  }

  async init() { await this.each(c => c.init()); }

  /** onRows gets each file's rows as soon as that file is read. */
  async queryCatalog(onRows?: (rows: NrhpRow[]) => void): Promise<NrhpRow[]> {
    return (await this.each(async c => {
      const rows = await c.queryCatalog(); onRows?.(rows); return rows;
    })).flat();
  }

  /** Files with no building in the viewport fetch nothing. */
  async queryViewport(viewport: Bbox, options: ViewportOptions = {}): Promise<{ rows: NrhpRow[]; stats: QueryStats }> {
    const parts = await this.each(c => c.queryViewport(viewport, options));
    const stats: QueryStats = { footerReads: this.footerReads, rowGroupsTotal: 0,
      rowGroupsSelected: [], rowGroupsFetched: [], cacheHits: 0, rows: 0 };
    for (const { stats: s } of parts) {
      // Number row groups across all files.
      stats.rowGroupsSelected.push(...s.rowGroupsSelected.map(i => i + stats.rowGroupsTotal));
      stats.rowGroupsFetched.push(...s.rowGroupsFetched.map(i => i + stats.rowGroupsTotal));
      stats.rowGroupsTotal += s.rowGroupsTotal; stats.cacheHits += s.cacheHits; stats.rows += s.rows;
    }
    return { rows: parts.flatMap(p => p.rows), stats };
  }
}
