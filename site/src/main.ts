import 'maplibre-gl/dist/maplibre-gl.css';
import './style.css';
import { GeoParquetProtocol } from './geoparquet/protocol';
import { modelsFromRows } from './geoparquet/catalog';
import { createMap } from './components/MapView';
import { SearchBox } from './components/SearchBox';
import { DetailPanel } from './components/DetailPanel';
import { StatusBar } from './components/StatusBar';
import type { NrhpModel } from './types';

const app = document.getElementById('app')!;
app.innerHTML = '<div id="map"></div><div id="hud"><b>NRHP — manual models</b></div>';
const hud = document.getElementById('hud')!;
const status = new StatusBar(hud);
const detail = new DetailPanel(app);
const protocol = new GeoParquetProtocol();
const states = protocol.client.clients.length;
let message = '', loaded = 0, done = false;
const setStatus = (text = message) => {
  message = text;
  const failed = protocol.client.failed.length;
  status.set([message, !done && `loading buildings (${loaded} of ${states} states)…`,
    done && failed && `${failed} state file${failed > 1 ? 's' : ''} failed to load`].filter(Boolean).join(' · '));
};
setStatus();
try {
  // Catalog (dots/search/extrusion exclusion) comes from the GeoParquet
  // itself: catalog columns only, no model blobs, no fallback. The map opens
  // without waiting for it, and each state is added as its file is read.
  const models: NrhpModel[] = [];
  let refresh = () => {};
  const catalog = protocol.client.queryCatalog(rows => {
    models.push(...modelsFromRows(rows)); loaded++; setStatus(); refresh();
  }).catch(error => console.error('Unable to load any buildings', error));
  const { map, layer, show, sync, zoomedOut } = await createMap(
    document.getElementById('map')!, models, protocol, detail, setStatus);
  const search = new SearchBox(hud, models, m => {
    map.flyTo({ center: [m.lon, m.lat], zoom: 17, pitch: 55, bearing: -18 }); show(m); });
  Object.assign(window, { __map: map, __layer: layer, __protocol: protocol });
  refresh = () => { sync(); search.refresh(); };
  refresh();
  await catalog; done = true;
  setStatus(models.length && zoomedOut()
    ? `${models.length} manual models · zoom in to load them in place` : message);
} catch (error) {
  console.error('Unable to load the map', error);
  done = true; status.set('Unable to load the map. Check the console for details.');
}
