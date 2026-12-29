import 'maplibre-gl/dist/maplibre-gl.css';
import './style.css';
import { GeoParquetProtocol } from './geoparquet/protocol';
import { modelsFromRows } from './geoparquet/catalog';
import { createMap } from './components/MapView';
import { SearchBox } from './components/SearchBox';
import { DetailPanel } from './components/DetailPanel';
import { StatusBar } from './components/StatusBar';

const app = document.getElementById('app')!;
app.innerHTML = '<div id="map"></div><div id="hud"><b>NRHP — manual models</b></div>';
const hud = document.getElementById('hud')!;
const status = new StatusBar(hud); status.set('Loading GeoParquet catalog…');
const detail = new DetailPanel(app);
const protocol = new GeoParquetProtocol();
try {
  // Catalog (dots/search/extrusion exclusion) comes from the GeoParquet
  // itself: catalog columns only, no model blobs, no fallback.
  const models = modelsFromRows(await protocol.client.queryCatalog());
  const missing = protocol.client.failed.length;
  status.set(`${models.length} manual models · zoom in to load them in place` +
    (missing ? ` · ${missing} state file${missing > 1 ? 's' : ''} failed to load` : ''));
  const { map, layer, show } = await createMap(
    document.getElementById('map')!, models, protocol, detail, s => status.set(s));
  new SearchBox(hud, models, m => {
    map.flyTo({ center: [m.lon, m.lat], zoom: 17, pitch: 55, bearing: -18 }); show(m); });
  Object.assign(window, { __map: map, __layer: layer, __protocol: protocol });
} catch (error) {
  console.error('Unable to load the map', error);
  status.set('Unable to load the map. Check the console for details.');
}
