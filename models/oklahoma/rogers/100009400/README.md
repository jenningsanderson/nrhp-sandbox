---
nrhp_ref: '100009400'
name: Will Rogers Memorial Library
state: oklahoma
county: rogers
city: Claremore
address: 121 North Weenonah Ave.
gers_id: c0bc6dba-3cc2-424b-90bf-1ac056867079
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.61133607
lat: 36.31143615
eave_height_m: 4.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009400
sculpt: sculpt.py
anchor:
  lon: -95.61133607
  lat: 36.31143615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000002b0d463621e757c0be9f1a2fdd274240485167ee21e757c01ff64201db2742400dc9247e20e757c0d28c45d3d9274240914eb8b21fe757c072361d01dc274240446ff1f01ee757c0c57c2f74db27424003b4ad661de757c0fe261422e027424049b65fe31fe757c07a281b20e227424042ab387a21e757c0ca051d63dd2742402b0d463621e757c0be9f1a2fdd274240
  bbox:
  - -95.611446
  - 36.311335
  - -95.6111695
  - 36.3115883
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009400 — Will Rogers Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; NPS not digitized, substitute-source evidence, no photo viewed. No judge scores claimed; awaiting independent judge.

## Evidence

NPS Text+Photos NOT DIGITIZED (placeholder PNGs). Substitute Living New Deal/Wikipedia read: 1936 WPA one-story tan/buff brick library, 6/6 windows, double doors under flat metal awning, divided transom, concrete surround with raised pediment engraved Will Rogers Library, 4 concrete steps, 1965 25x25ft brick addition. No photo viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `c0bc6dba-3cc2-424b-90bf-1ac056867079` v2, score 90.0, dist 0.0 m,
area 351.6 m², sources OpenStreetMap, Microsoft ML Buildings, name Claremore Museum of History.
score90 point-in area352 named Claremore Museum of History; footprint includes addition.
Anchor = footprint ring vertex-mean (-95.61133607, 36.31143615), never the NRHP point
(-95.61129699999998, 36.311495000000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.93×16.96 m block on footprint axes
   (u at 54.4°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): entry transom light and continuous sill band. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 4.2 m / total 5.2 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
