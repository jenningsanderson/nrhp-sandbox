---
nrhp_ref: '83002988'
name: Durlin Hotel
state: arizona
county: mohave
city: Oatman
address: Main St.
gers_id: da8ced14-0e4d-4786-a541-5885e29b022b
overture_version: 2
status: finished
held_reason: null
lon: -114.3836761
lat: 35.0266794
eave_height_m: 6.6
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002988.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002988.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002988
sculpt: sculpt.py
anchor:
  lon: -114.3836761
  lat: 35.0266794
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d6f95c128c985cc0e7d6b5076b834140a68691b98d985cc09847a3a76d8341400ae7093a90985cc02fa3586e698341403a5ad5928e985cc07e326bce66834140d6f95c128c985cc0e7d6b5076b834140
  bbox:
  - -114.3838029
  - 35.0265749
  - -114.3835493
  - 35.0267839
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 83002988 — Durlin Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1924 two-story poured adobe-conglomerate hotel, 47x66ft, textured stucco, shallow hip corrugated-metal roof, gablet ventilators front/rear ridgeline, symmetrical four-bay arcade (frame+stucco) on five square concrete columns on battered bases, raised recessed entry with transom + paired 4-light casements, double-hung flanking, four 1/1 double-hung second level, rough-cut stone foundation, three concrete steps. Photos 1+3 viewed.

## Match decision

Chosen GERS `da8ced14-0e4d-4786-a541-5885e29b022b` v2, score 90.0, dist 0.0 m,
area 254.3 m², sources OpenStreetMap, Microsoft ML Buildings.
Point-in-footprint score90 dist0 area254.3m2 (20x12.8m vs 47x66ft=14.3x20.1m); margin 57.3 over Oatman Theatre.
Anchor = footprint ring vertex-mean (-114.38367610, 35.02667940), never the NRHP point
(-114.38364818399998, 35.02676888600007). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20.0×12.8 m block on footprint axes (u at 45.7°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

Heights eave 6.6 m / total 7.9 m from form stories + photo proportion.
Palette wall [0.78, 0.72, 0.64, 1] / roof [0.58, 0.56, 0.54, 1] / accent [0.3, 0.26, 0.22, 1], texture stucco, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 83002988 Durlin Hotel (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: rear/side elevations are blank and gablet ventilators are undersized
footprintProblem: none

## Critique
Shallow hip corrugated roof, four-bay arcade on five columns, raised recessed entry and four second-level 1/1 windows match the nomination and photos; stucco palette is plausible. Arcade arches are regular with no over-complication. Minor: stone foundation/steps and front+rear gablets need emphasis, but overall identifiable.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.
