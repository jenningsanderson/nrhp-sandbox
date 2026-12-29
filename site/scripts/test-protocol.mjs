// Live test: each state's footer once, Helena viewport range query, cache hit.
import { GeoParquetProtocol } from '../src/geoparquet/protocol.ts';
let requests=0, bytes=0; const orig=globalThis.fetch;
globalThis.fetch=async(...a)=>{const r=await orig(...a); requests++;
  bytes+=Number(r.headers.get('content-length')||0); return r;};
const p=new GeoParquetProtocol();
await Promise.all([p.init(),p.init()]);           // deduped init
const helena={xmin:-112.1,ymin:46.55,xmax:-111.95,ymax:46.65};
const q1=await p.client.queryViewport(helena);
const afterFirst={requests,bytes};
const q2=await p.client.queryViewport(helena);    // all cache hits
const gj=JSON.parse(new TextDecoder().decode(
  (await p.handle('geoparquet://viewport.geojson?bbox=-112.1,46.55,-111.95,46.65')).data));
console.log(JSON.stringify({footerReads:p.client.footerReads,
  rowGroupsTotal:q1.stats.rowGroupsTotal,selected:q1.stats.rowGroupsSelected,
  fetched:q1.stats.rowGroupsFetched,rows:q1.rows.length,
  blobBytes:q1.rows[0]?.model_blob?.byteLength,
  secondFetch:{fetched:q2.stats.rowGroupsFetched,cacheHits:q2.stats.cacheHits},
  requestsAfterFirst:afterFirst,totalRequests:requests,geojsonFeatures:gj.features.length},null,1));
if(p.client.footerReads!==p.client.clients.length||p.client.failed.length||!q1.rows.length||q2.stats.rowGroupsFetched.length)process.exit(1);
