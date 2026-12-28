import 'maplibre-gl/dist/maplibre-gl.css';
import './style.css';
import type { ManifestModel } from './types';
import { GeoParquetProtocol } from './geoparquet/protocol';
import { createMap } from './components/MapView';
import { SearchBox } from './components/SearchBox';
import { DetailPanel } from './components/DetailPanel';
import { StatusBar } from './components/StatusBar';

const MANIFEST_URL = import.meta.env.VITE_MANIFEST_URL ??
  'https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/models/montana/manifest-web.json';
const app = document.getElementById('app')!;
app.innerHTML = '<div id="map"></div><div id="hud"><b>Montana NRHP — manual models</b></div>';
const hud = document.getElementById('hud')!;
const status = new StatusBar(hud); status.set('Loading models index…');
const detail = new DetailPanel(app);
const protocol = new GeoParquetProtocol();
void protocol.init(); // footer once at initialization

const manifest = await fetch(MANIFEST_URL).then(r => {
  if (!r.ok) throw new Error('manifest ' + r.status); return r.json(); });
const models = manifest.models as ManifestModel[];
status.set(`${models.length} manual models · zoom in to load them in place`);
const { map, layer, show } = await createMap(
  document.getElementById('map')!, models, protocol, detail, s => status.set(s));
new SearchBox(hud, models, m => {
  map.flyTo({ center: [m.lon, m.lat], zoom: 17, pitch: 55, bearing: -18 }); show(m); });
Object.assign(window, { __map: map, __layer: layer, __protocol: protocol });
