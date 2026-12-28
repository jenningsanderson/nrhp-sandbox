import 'maplibre-gl/dist/maplibre-gl.css';
import './style.css';
import { GeoParquetProtocol } from './geoparquet/protocol';
import { createMap } from './components/MapView';
import { DetailPanel } from './components/DetailPanel';
import { StatusBar } from './components/StatusBar';

const app = document.getElementById('app')!;
app.innerHTML = '<div id="map"></div><div id="hud"><b>NRHP — manual models</b></div>';
const hud = document.getElementById('hud')!;
const status = new StatusBar(hud); status.set('Loading map…');
const detail = new DetailPanel(app);
const protocol = new GeoParquetProtocol();
try {
  const { map, layer, show } = await createMap(
    document.getElementById('map')!, protocol, detail, s => status.set(s));
  Object.assign(window, { __map: map, __layer: layer, __protocol: protocol });
} catch (error) {
  console.error('Unable to load the map', error);
  status.set('Unable to load the map. Check the console for details.');
}
