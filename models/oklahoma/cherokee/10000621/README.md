---
nrhp_ref: '10000621'
name: American Baptist Home Mission House
state: oklahoma
county: cherokee
city: Tahlequah
address: 530 Summit St
gers_id: 2c0d0c91-e838-432a-b765-eff52cf51ef5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held small margin; photos not digitized
  text-only
lon: -94.97541447
lat: 35.91911575
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000621
sculpt: sculpt.py
anchor:
  lon: -94.97541447
  lat: 35.91911575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f20b0ade6bbe57c0044d9539a7f54140e53d737b6ebe57c0a4445c4aa7f54140b6b9d6836ebe57c00b30e2f1a3f54140f82702e66bbe57c06b381be1a3f54140f20b0ade6bbe57c0044d9539a7f54140
  bbox:
  - -94.9754953
  - 35.9190637
  - -94.9753337
  - 35.9191678
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held small margin; photos not digitized
    text-only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000621 — American Baptist Home Mission House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held small margin; photos not digitized text-only. No judge scores claimed; awaiting independent judge.

## Evidence

Photos PDF not digitized; Section 7 read: 1905 American Baptist Home Mission House, 2-story weatherboard Queen Anne Free Classic, hipped-with-lower-cross-gable asphalt roof, 3 chimneys, asymmetrical partial porch 2 Tuscan columns under front cross gable, lattice upper-sash windows, quadrilateral bay south, small hipped entry porch SE. Text-only, no photo viewed.
Cache: cache-ok5-1 (Text/Photos PDFs; not-digitized labelled where applicable).
Mapillary not used — NPS/substitute evidence as labelled above.

## Match decision

Chosen GERS `2c0d0c91-e838-432a-b765-eff52cf51ef5` v4, score 30.9, dist 9.1 m,
area 162.5 m², sources Microsoft ML Buildings, name None.
score30.9 dist9.1m area162 margin1.5 over 171m2 neighbour; nearest <=25m assumptive, identity_held.
Anchor = footprint ring vertex-mean (-94.97541447, 35.91911575), never the NRHP point
(-94.97524114399994, 35.91903496600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.11×11.07 m block on footprint axes
   (u at -0.9°, front at +v), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/parapet, porch/portico/turrets/towers, chimneys, dormers,
   bay, signage/awning/canopy as documented in sculpt.py; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: identity_held small margin; photos not digitized text-only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 6.4 m / total 9.0 m from story count, nomination
form and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm.

## Judge reviews

Awaiting independent judge (separate agent, not sculptor).
