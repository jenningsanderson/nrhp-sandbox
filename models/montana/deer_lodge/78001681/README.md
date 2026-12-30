---
nrhp_ref: '78001681'
nrhp_refs_all:
- '78001681'
name: Deer Lodge County Courthouse
state: montana
county: Deer Lodge
county_slug: deer_lodge
city: Anaconda
address: U.S. 10
gers_id: a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3
status: finished
publishable: true
held_reason: null
lon: -112.95514736969697
lat: 46.12319989393939
eave_height_m: 10.66
total_height_m: 27.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001681
quality:
  verdict: unjudged-legacy
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: No judge verdict or rubric scores recorded; sculpting package verdict UNJUDGED (no JUDGE.md).
    Status field (finished/held) is not a quality verdict.
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: null
sculpt: sculpt.py
source_script: pipeline/manual/78001681.py
model_file: models/montana/deer_lodge/models-by-gers/a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3.gltf
index: models/montana/deer_lodge/index.yaml
anchor:
  lon: -112.95514736969697
  lat: 46.12319989393939
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000002100000083c53c86223d5cc052eba28dc80f47409aeac9fc233d5cc0872c770bc90f4740d6027b4c243d5cc0940e7b46c70f47408e9834a1243d5cc0ed3fd763c70f4740a05f4a13253d5cc0ef0390dac40f474041e4e3c9243d5cc012503cc2c40f474064bac61d253d5cc019ff3ee3c20f47402fa704c4243d5cc02b0e0cc5c20f474053831f8b233d5cc0eac2595bc20f4740d0e91e7e233d5cc03d1dd9a6c20f474042d6ae64223d5cc0204ce548c20f4740dcc8867f223d5cc0bb5862afc10f474048f8dedf203d5cc0a35e4b23c10f4740662893bf203d5cc08b02d8dbc10f4740c6c03a8e1f3d5cc09db58075c10f47401fdb8d991f3d5cc06ed5bf35c10f4740c72297491e3d5cc0868d57c5c00f47402ceba3f81d3d5cc09c251296c20f474056f723a01d3d5cc043f4b578c20f4740272e6c721d3d5cc03d31467fc30f4740d3eaf5381d3d5cc0e3cb9fcac40f47407427d87f1d3d5cc02ac01ce2c40f4740cdcefd301d3d5cc02f1bf8acc60f47400e5c2f971e3d5cc029a03f23c70f4740677682a21e3d5cc0d040d1e1c60f47409c9db1d41f3d5cc0940e7b46c70f4740252598c51f3d5cc00be3b89dc70f47408aea083b203d5cc0c94f4fc4c70f474066b2c92b213d5cc005680014c80f4740b3f0506f213d5cc023ddcf29c80f4740b9235289213d5cc0767f06e5c70f4740d1bea893223d5cc0ab92c83ec80f474083c53c86223d5cc052eba28dc80f4740
  bbox:
  - -112.9553904
  - 46.1230704
  - -112.9549067
  - 46.1233229
  index_anchor_offset_m: 2.58
---

# 78001681 — Deer Lodge County Courthouse

U.S. 10, Anaconda, Deer Lodge County, Montana.

Status **finished**. GERS `a8d7aad4-2714-4bc9-a58a-eb6ddbc6b3d3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001681.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Evidence (from index.yaml)

- stately three story stone structure has a lofty dome elevated above a two-tiered tower centrally positioned in the balanced composition
- exterior walls are load bearing and are of a dressed sandstone, buff in color
- steep hip roof is broken in line by the gabled roofs of the east and west wings which project slightly and by the main (north) entry projection
- corners project slightly, as does the rear wing, and these have hipped roofs
- central tower has two tiers, with the upper one being smaller than the lower. Both are penetrated by openings, arched, small circular or flatheaded
- four point dome surmounted by a small cupola with a steep pyramidal roof

## Gaps

- TEXT-vs-PHOTO MISMATCH flagged: text steep hip roof + four-point dome + steep pyramidal cupola cap; photo p.1 shows shallow roof behind cornice, smooth round/bell dome, small open cupola with spire. Modeled as photographed.
- Single north photo, trees obscure wing bays; east entry from text, south/west fenestration inferred symmetrically. Tower arcade interiors dark/inferred.
- Overture height 10.66 m treated as cornice approx; tower/dome heights by photo proportion, labeled inference. Lettering on pediment not modeled as text geometry.

## Judge / review summary

_No judge/review summary recorded in index.yaml._
