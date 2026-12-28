import type { ManifestModel } from '../types';
import type { NrhpRow } from './client';

export function modelsFromRows(rows: NrhpRow[]): ManifestModel[] {
  // Published blobs are GLB since the efficiency pass (was glTF JSON);
  // accept both so a format change never silently empties the map.
  return rows.filter(r => r.publishable !== false &&
      (r.model_format === 'glb' || r.model_format === 'gltf') && r.model_blob)
    .map(r => {
      const provenance = r.provenance_json ? JSON.parse(r.provenance_json) : {};
      const materials = r.materials_json ? JSON.parse(r.materials_json) : {};
      const ref = r.nrhp_refs?.[0] || r.gers_id;
      return {
        ref, gers: r.gers_id, name: r.name || ref, lon: r.lon, lat: r.lat,
        city: r.city, county: r.county, address: r.address,
        total: r.height_m, bytes: r.model_bytes, materials,
        iterations: provenance.iterations, triangles: provenance.triangles,
        footprintMismatch: provenance.footprintMismatch, gaps: provenance.gaps,
      };
    });
}
