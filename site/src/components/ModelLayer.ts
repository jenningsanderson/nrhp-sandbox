// Three.js custom layer: resident manual models (cap 40), blobs from
// GeoParquet protocol client, manifest-path fallback.
import maplibregl from 'maplibre-gl';
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import type { ManifestModel } from '../types';
import type { GeoParquetClient, NrhpRow } from '../geoparquet/client';

export const MAX_LOADED = 40, MAX_CONCURRENT = 4, MIN_MODEL_ZOOM = 13.5;
const S3_BASE = 'https://yetigeolabs-nrhp-usw2.s3.us-west-2.amazonaws.com/';

export class ModelLayer implements maplibregl.CustomLayerInterface {
  id = 'nrhp-manual-models'; type = 'custom' as const; renderingMode = '3d' as const;
  rows = new Map<string, NrhpRow>();          // gers -> parquet row (blob)
  parquetOk: boolean | null = null;
  lastStats: unknown = null;
  private loaded = new Map<string, { scene: THREE.Group; model: ManifestModel; lastUsed: number }>();
  private loading = new Set<string>(); private queue: ManifestModel[] = [];
  private active = 0; private loader = new GLTFLoader();
  private renderer?: THREE.WebGLRenderer; private scene?: THREE.Scene;
  private camera = new THREE.Camera();
  constructor(private map: maplibregl.Map, private models: ManifestModel[],
              private client: GeoParquetClient,
              private onStatus: (s: string) => void) {}

  get loadedCount() { return this.loaded.size; }
  loadedRefs() { return [...this.loaded.keys()]; }

  onAdd(_map: maplibregl.Map, gl: WebGLRenderingContext) {
    this.scene = new THREE.Scene();
    this.scene.add(new THREE.AmbientLight(0xffffff, 1.7));
    const sun = new THREE.DirectionalLight(0xffffff, 2.0);
    sun.position.set(-120, 220, -80); this.scene.add(sun);
    this.renderer = new THREE.WebGLRenderer({ canvas: this.map.getCanvas(), context: gl, antialias: true });
    this.renderer.autoClear = false;
    void this.refresh();
  }
  render(_gl: WebGLRenderingContext, args: maplibregl.CustomRenderMethodInput) {
    if (!this.renderer || !this.scene) return;
    const main = new THREE.Matrix4().fromArray(args.defaultProjectionData.mainMatrix);
    for (const { scene: obj, model } of this.loaded.values()) {
      if (obj.userData.altitude == null) this.place(obj);
      const merc = maplibregl.MercatorCoordinate.fromLngLat([model.lon, model.lat], obj.userData.altitude ?? 0);
      const s = merc.meterInMercatorCoordinateUnits();
      const m = new THREE.Matrix4().makeTranslation(merc.x, merc.y, merc.z)
        .multiply(new THREE.Matrix4().makeScale(s, -s, s))
        .multiply(new THREE.Matrix4().makeRotationX(Math.PI / 2));
      this.camera.projectionMatrix = main.clone().multiply(m);
      const prev: boolean[] = [];
      for (const e of this.loaded.values()) { prev.push(e.scene.visible); e.scene.visible = e.scene === obj; }
      this.renderer.resetState(); this.renderer.render(this.scene, this.camera);
      let i = 0; for (const e of this.loaded.values()) e.scene.visible = prev[i++];
    }
  }
  private place(obj: THREE.Group) {
    const m = obj.userData.model as ManifestModel;
    obj.userData.altitude = this.map.queryTerrainElevation([m.lon, m.lat]);
  }
  private unload(ref: string) {
    const e = this.loaded.get(ref); if (!e) return;
    this.scene?.remove(e.scene);
    e.scene.traverse(o => { const mesh = o as THREE.Mesh; mesh.geometry?.dispose?.(); });
    this.loaded.delete(ref);
  }
  private pump() {
    while (this.active < MAX_CONCURRENT && this.queue.length) {
      const model = this.queue.shift()!;
      if (this.loaded.has(model.ref) || this.loading.has(model.ref)) continue;
      this.loading.add(model.ref); this.active++;
      const done = (gltf: { scene: THREE.Group }) => {
        this.loading.delete(model.ref); this.active--;
        gltf.scene.userData.model = model; gltf.scene.userData.altitude = null;
        this.loaded.set(model.ref, { scene: gltf.scene, model, lastUsed: Date.now() });
        this.scene?.add(gltf.scene); this.place(gltf.scene);
        while (this.loaded.size > MAX_LOADED) {
          const oldest = [...this.loaded.entries()].sort((a, b) => a[1].lastUsed - b[1].lastUsed)[0];
          this.unload(oldest[0]);
        }
        this.map.triggerRepaint(); this.pump();
      };
      const err = (e: unknown) => { this.loading.delete(model.ref); this.active--;
        console.warn('model load failed', model.ref, e); this.pump(); };
      const blob = this.rows.get(model.gers)?.model_blob;
      if (blob) {
        const buf = blob instanceof Uint8Array
          ? blob.buffer.slice(blob.byteOffset, blob.byteOffset + blob.byteLength) : blob;
        this.loader.parse(buf as ArrayBuffer, '', done, err);
      } else this.loader.load(S3_BASE + model.path.replace(/^\//, ''), done, undefined, err);
    }
  }
  async refresh() {
    if (this.map.getZoom() < MIN_MODEL_ZOOM) {
      for (const ref of [...this.loaded.keys()]) this.unload(ref);
      this.queue.length = 0;
      this.onStatus(`${this.models.length} manual models · zoom in to load them in place`);
      return;
    }
    const b = this.map.getBounds(), c = this.map.getCenter();
    const padX = (b.getEast() - b.getWest()) * 0.6, padY = (b.getNorth() - b.getSouth()) * 0.6;
    const bbox = { xmin: b.getWest() - padX, xmax: b.getEast() + padX,
                   ymin: b.getSouth() - padY, ymax: b.getNorth() + padY };
    const wanted = this.models
      .filter(m => m.lon >= bbox.xmin && m.lon <= bbox.xmax && m.lat >= bbox.ymin && m.lat <= bbox.ymax)
      .sort((a, z) => (a.lon - c.lng) ** 2 + (a.lat - c.lat) ** 2 - ((z.lon - c.lng) ** 2 + (z.lat - c.lat) ** 2))
      .slice(0, MAX_LOADED);
    if (this.parquetOk !== false) {
      try {
        const { rows, stats } = await this.client.queryViewport(bbox);
        for (const r of rows) this.rows.set(r.gers_id, r);
        this.parquetOk = true; this.lastStats = stats;
      } catch (e) { this.parquetOk = false; console.warn('geoparquet failed, manifest fallback', e); }
    }
    const wantedRefs = new Set(wanted.map(m => m.ref));
    for (const ref of [...this.loaded.keys()]) if (!wantedRefs.has(ref)) this.unload(ref);
    for (const m of wanted) {
      const e = this.loaded.get(m.ref);
      if (e) { e.lastUsed = Date.now(); if (e.scene.userData.altitude == null) this.place(e.scene); }
      else if (!this.loading.has(m.ref) && !this.queue.includes(m)) this.queue.push(m);
    }
    this.pump();
    this.onStatus(`${this.models.length} manual models · ${this.loaded.size} loaded here · ` +
      (this.parquetOk ? 'GeoParquet (S3 range)' : 'manifest fallback'));
    this.map.triggerRepaint();
  }
}
