import 'maplibre-gl/dist/maplibre-gl.css';
import './style.css';
import { GeoParquetProtocol } from './geoparquet/protocol';
import { modelsFromRows } from './geoparquet/catalog';
import { createMap } from './components/MapView';
import { ZOOMED_OUT } from './components/ModelLayer';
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
const models: NrhpModel[] = [];
let message = '', loaded = 0, done = false;
const setStatus = (text = message) => {
  message = text;
  const { clients: { length: states }, failed: { length: failed } } = protocol.client;
  const shown = message === ZOOMED_OUT && done && models.length
    ? `${models.length} manual models · zoom in to load them in place` : message;
  status.set([shown, !done && `loading buildings${states ? ` (${loaded} of ${states} states)` : ''}…`,
    done && failed && `${failed} state file${failed > 1 ? 's' : ''} failed to load`].filter(Boolean).join(' · '));
};
setStatus();
try {
  // The map opens without waiting for the buildings (dots/search), and each
  // state is added as its list is read.
  let refresh = () => {};
  const catalog = protocol.client.queryCatalog(rows => {
    models.push(...modelsFromRows(rows)); loaded++; setStatus(); refresh();
  }).catch(error => console.error('Unable to load any buildings', error));
  const { map, layer, show, sync } = await createMap(
    document.getElementById('map')!, models, protocol, detail, setStatus);
  const search = new SearchBox(hud, models, m => {
    map.flyTo({ center: [m.lon, m.lat], zoom: 17, pitch: 55, bearing: -18 }); show(m); });
  Object.assign(window, { __map: map, __layer: layer, __protocol: protocol });
  refresh = () => { sync(); search.refresh(); };
  refresh();
  await catalog; done = true;
  setStatus();
} catch (error) {
  console.error('Unable to load the map', error);
  done = true; status.set('Unable to load the map. Check the console for details.');
}
