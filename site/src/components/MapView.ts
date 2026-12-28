// Map component: Americana style, Overture building extrusions (NRHP
// footprints excluded), terrain, dots, ModelLayer, click/search wiring.
import maplibregl from 'maplibre-gl';
import { Protocol } from 'pmtiles';
import type { ManifestModel } from '../types';
import { GeoParquetProtocol } from '../geoparquet/protocol';
import { ModelLayer } from './ModelLayer';
import { DetailPanel } from './DetailPanel';

export async function createMap(container: HTMLElement, models: ManifestModel[],
    protocol: GeoParquetProtocol, detail: DetailPanel,
    onStatus: (s: string) => void) {
  const byRef = new Map(models.map(m => [m.ref, m]));
  try { maplibregl.addProtocol('pmtiles', new Protocol().tile); } catch {}
  protocol.register(maplibregl);   // geoparquet:// + footer read once
  const style = await fetch('https://americanamap.org/style.json').then(r => r.json());
  style.sources.buildings = { type: 'vector',
    url: 'pmtiles://https://tiles.overturemaps.org/2026-11-18.0/buildings.pmtiles',
    attribution: '© Overture Maps Foundation' };
  style.sources.dem = { type: 'raster-dem',
    tiles: ['https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'],
    encoding: 'terrarium', tileSize: 256, maxzoom: 15,
    attribution: 'Terrain Tiles (Mapzen/AWS Open Data)' };
  style.layers = style.layers.filter((l: { id: string }) => l.id !== 'building');
  style.layers.push({ id: 'buildings-3d', type: 'fill-extrusion', source: 'buildings',
    'source-layer': 'building', minzoom: 13,
    filter: ['!', ['in', ['get', 'id'], ['literal', models.map(m => m.gers)]]],
    paint: { 'fill-extrusion-color': ['match', ['get', 'subtype'], 'commercial', '#b49a72',
        'industrial', '#9a8f7d', 'civic', '#c2b096', 'education', '#c2b096', '#b7a58c'],
      'fill-extrusion-height': ['coalesce', ['get', 'height'],
        ['*', ['coalesce', ['get', 'num_floors'], 1], 3.2], 5],
      'fill-extrusion-base': 0, 'fill-extrusion-opacity': 0.92 } });
  style.terrain = { source: 'dem', exaggeration: 1 };

  const startRef = new URLSearchParams(location.search).get('ref');
  const start = startRef ? byRef.get(startRef) : undefined;
  const map = new maplibregl.Map({ container, style,
    center: start ? [start.lon, start.lat] : [-110.0, 47.05],
    zoom: start ? 17 : 6.2, pitch: start ? 55 : 0, bearing: start ? -18 : 0,
    maxPitch: 85, hash: true });
  map.addControl(new maplibregl.NavigationControl({ visualizePitch: true }), 'top-right');
  map.addControl(new maplibregl.GeolocateControl(
    { trackUserLocation: true }), 'top-right');

  const layer = new ModelLayer(map, models, protocol.client, onStatus);
  const show = (m: ManifestModel) => detail.show(m, layer.rows.get(m.gers));
  map.on('load', () => {
    map.addSource('nrhp-dots', { type: 'geojson', data: { type: 'FeatureCollection',
      features: models.map(m => ({ type: 'Feature' as const,
        properties: { ref: m.ref, name: m.name },
        geometry: { type: 'Point' as const, coordinates: [m.lon, m.lat] } })) } });
    map.addLayer({ id: 'nrhp-dots', type: 'circle', source: 'nrhp-dots', maxzoom: 15,
      paint: { 'circle-radius': ['interpolate', ['linear'], ['zoom'], 5, 2.5, 10, 4, 14, 6],
        'circle-color': '#a33b20', 'circle-stroke-color': '#fff', 'circle-stroke-width': 1,
        'circle-opacity': ['interpolate', ['linear'], ['zoom'], 13, 0.95, 15, 0.25] } });
    map.addLayer(layer);
    map.on('moveend', () => void layer.refresh());
    map.on('idle', () => void layer.refresh());
    if (start) show(start);
  });
  map.on('click', 'nrhp-dots', e => {
    const m = byRef.get(e.features?.[0]?.properties?.ref); if (m) show(m);
  });
  map.on('click', e => {
    if (map.getZoom() < 13) return;
    let best: ManifestModel | null = null, bestD = Infinity;
    for (const m of models) {
      const d = Math.hypot((m.lon - e.lngLat.lng) * Math.cos(e.lngLat.lat * Math.PI / 180) * 111320,
                           (m.lat - e.lngLat.lat) * 110540);
      if (d < bestD) { bestD = d; best = m; }
    }
    if (best && bestD < Math.max(40, 4000 / 2 ** (map.getZoom() - 13))) show(best);
  });
  map.on('mouseenter', 'nrhp-dots', () => map.getCanvas().style.cursor = 'pointer');
  map.on('mouseleave', 'nrhp-dots', () => map.getCanvas().style.cursor = '');
  return { map, layer, show };
}
