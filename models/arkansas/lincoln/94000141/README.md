---
nrhp_ref: '94000141'
name: Lincoln County Courthouse
state: arkansas
county: lincoln
city: Star City
address: 300 S. Drew St.
gers_id: 7ed06dc2-ce3b-4b11-8a85-76435fbe4f46
overture_version: 4
status: finished
held_reason: null
lon: -91.84455672
lat: 33.93980495
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000141
sculpt: sculpt.py
anchor:
  lon: -91.84455672
  lat: 33.93980495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f4e4f5bb0bf656c0d723c3e050f84040e16d94ab0ef656c0e860a2e650f84040fecb5aaf0ef656c07a47d7964bf840401c2a21b30ef656c01e3dd92846f84040fa00eec30bf656c00c00fa2246f840401243bcbf0bf656c0f191de814bf84040f4e4f5bb0bf656c0d723c3e050f84040
  bbox:
  - -91.8446472
  - 33.9396404
  - -91.8444662
  - 33.9399689
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000141 — Lincoln County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1943 two-story buff-brick/limestone Art Deco courthouse (Wittenberg & Deloney), flat roof behind parapet, one brick chimney, full basement. West front central taller limestone section, 4 triangular stepped pilasters dividing 5 bays, central double-leaf entry under flat metal canopy, 2 tiers concrete steps brick parapets, two 10-pane awning windows each side 1st floor, five 16-pane awning windows 11ft2.5in 2nd floor, limestone inscription band above; flanking wings project 5ft3.5in, centre-bay triple windows each floor; north 5 bays central entry/glass porch, east rear similar without limestone, T-stair, south like north no entry, breezeway to noncontributing jail (not modelled). Text PDF photos pages present in cache.

## Match decision

Chosen GERS `7ed06dc2-ce3b-4b11-8a85-76435fbe4f46` v4, score 115.0, dist 0.0 m,
area 599.6 m², sources OpenStreetMap, Microsoft ML Buildings. score 115.0 point-in-footprint, name-sim 1.00, margin 66.5 over Sheriff's Office south; 36.2x16.6m fits long N-S block. Identity high.
Anchor = footprint ring vertex-mean (-91.84455672, 33.93980495), never the NRHP point
(-91.84461838999994, 33.939647559000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.2×16.6 m on footprint axes (u at 90°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.

Eave 8.2m/total 9.0m central section, from two tall storeys + documented 3.4m second-story windows; Overture height 6.0m is below eave, not used. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 94000141 Lincoln County Courthouse

Scores: 4/4/3/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Art Deco identity is muted: triangular stepped pilasters are plain rectangular strips, limestone centre/wings barely contrast with buff brick, and flanking-wing projection is not modelled as documented.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 text in cache (photos not separately rendered by judge). Two-storey flat-roof/parapet block, taller central west section, five tall second-floor windows, paired first-floor windows, triple wing windows, central entry/canopy/steps, inscription band, side/rear entries and one chimney match description. Extra rear canopy/steps and uniform side doors overstate rear/south. Materials buff brick/limestone present but contrast weak in render; roof cap reads pale. Regression/detail: window rhythm regular, chimney single, no dormers/spire; pilaster silhouette is the main detail loss.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.
