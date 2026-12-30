// Map component: Americana style, Overture building extrusions (NRHP
// footprints excluded), dots, ModelLayer, click/search wiring.
import maplibregl from 'maplibre-gl';
import { Protocol } from 'pmtiles';
import type { NrhpModel } from '../types';
import { GeoParquetProtocol } from '../geoparquet/protocol';
import { MIN_MODEL_ZOOM, ModelLayer } from './ModelLayer';
import { DetailPanel } from './DetailPanel';

/** `models` can still be filling up: call the returned sync() after adding to it. */
export async function createMap(container: HTMLElement, models: NrhpModel[],
    protocol: GeoParquetProtocol, detail: DetailPanel,
    onStatus: (s: string) => void) {
  const byRef = new Map<string, NrhpModel>();
  try { maplibregl.addProtocol('pmtiles', new Protocol().tile); } catch {}
  protocol.register(maplibregl);   // geoparquet:// + footer read once
  const style = await fetch('https://americanamap.org/style.json').then(r => r.json());
  style.sources.buildings = { type: 'vector',
    url: 'pmtiles://https://tiles.overturemaps.org/2026-11-18.0/buildings.pmtiles',
    attribution: '© Overture Maps Foundation' };
  // Flat map: drop the style's hill shading and its elevation tiles as well.
  delete style.sources.dem;
  style.layers = style.layers.filter((l: { id: string; source?: string }) =>
    l.id !== 'building' && l.source !== 'dem');
  style.layers.push({ id: 'buildings-3d', type: 'fill-extrusion', source: 'buildings',
    'source-layer': 'building', minzoom: 13,
    paint: { 'fill-extrusion-color': ['match', ['get', 'subtype'], 'commercial', '#b49a72',
        'industrial', '#9a8f7d', 'civic', '#c2b096', 'education', '#c2b096', '#b7a58c'],
      'fill-extrusion-height': ['coalesce', ['get', 'height'],
        ['*', ['coalesce', ['get', 'num_floors'], 1], 3.2], 5],
      'fill-extrusion-base': 0, 'fill-extrusion-opacity': 0.92 } });
  style.sources['nrhp-dots'] = { type: 'geojson', data: { type: 'FeatureCollection', features: [] } };
  style.layers.push({ id: 'nrhp-dots', type: 'circle', source: 'nrhp-dots', maxzoom: 15,
    paint: { 'circle-radius': ['interpolate', ['linear'], ['zoom'], 5, 2.5, 10, 4, 14, 6],
      'circle-color': '#a33b20', 'circle-stroke-color': '#fff', 'circle-stroke-width': 1,
      'circle-opacity': ['interpolate', ['linear'], ['zoom'], 13, 0.95, 15, 0.25] } });

  // A ?ref= link opens on that building once its state has loaded.
  let startRef = new URLSearchParams(location.search).get('ref');
  const keepView = location.hash.length > 1;   // the URL already says where to look
  const map = new maplibregl.Map({ container, style,
    center: [-110.0, 47.05], zoom: 6.2, maxPitch: 85, hash: true });
  map.addControl(new maplibregl.NavigationControl({ visualizePitch: true }), 'top-right');
  map.addControl(new maplibregl.GeolocateControl(
    { trackUserLocation: true }), 'top-right');

  const layer = new ModelLayer(map, protocol.client, onStatus, () => {});
  const show = (m: NrhpModel) => detail.show(m, layer.rows.get(m.gers));
  let ready = false;
  const sync = () => {
    if (!ready || byRef.size === models.length) return;
    for (const m of models) byRef.set(m.ref, m);
    map.getSource<maplibregl.GeoJSONSource>('nrhp-dots')!.setData({ type: 'FeatureCollection',
      features: models.map(m => ({ type: 'Feature' as const,
        properties: { ref: m.ref, name: m.name },
        geometry: { type: 'Point' as const, coordinates: [m.lon, m.lat] } })) });
    // Our model stands in for the plain extrusion of the same building.
    map.setFilter('buildings-3d', ['!', ['in', ['get', 'id'], ['literal', models.map(m => m.gers)]]]);
    const start = startRef ? byRef.get(startRef) : undefined;
    if (start) {
      startRef = null;
      if (!keepView) map.jumpTo({ center: [start.lon, start.lat], zoom: 17, pitch: 55, bearing: -18 });
      show(start);
    }
  };
  map.once('style.load', () => {
    map.addLayer(layer);
    map.on('moveend', () => void layer.refresh());
    map.on('idle', () => void layer.refresh());
    ready = true; sync();
  });
  map.on('click', 'nrhp-dots', e => {
    const m = byRef.get(e.features?.[0]?.properties?.ref); if (m) show(m);
  });
  map.on('click', e => {
    if (map.getZoom() < 13) return;
    let best: NrhpModel | null = null, bestD = Infinity;
    for (const m of models) {
      const d = Math.hypot((m.lon - e.lngLat.lng) * Math.cos(e.lngLat.lat * Math.PI / 180) * 111320,
                           (m.lat - e.lngLat.lat) * 110540);
      if (d < bestD) { bestD = d; best = m; }
    }
    if (best && bestD < Math.max(40, 4000 / 2 ** (map.getZoom() - 13))) show(best);
  });
  map.on('mouseenter', 'nrhp-dots', () => map.getCanvas().style.cursor = 'pointer');
  map.on('mouseleave', 'nrhp-dots', () => map.getCanvas().style.cursor = '');
  const zoomedOut = () => map.getZoom() < MIN_MODEL_ZOOM;
  return { map, layer, show, sync, zoomedOut };
}
