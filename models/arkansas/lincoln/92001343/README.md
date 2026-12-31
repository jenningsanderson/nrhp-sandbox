---
nrhp_ref: '92001343'
name: Crow, Oscar, House
state: arkansas
county: lincoln
city: Star City
address: 404 Washington St.
gers_id: b3d6fc66-7045-409d-8816-846e4e7ea38d
overture_version: 4
status: held
held_reason: 'identity held: see README match decision'
lon: -91.84757255
lat: 33.93912535
eave_height_m: 3.2
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001343
sculpt: sculpt.py
anchor:
  lon: -91.84757255
  lat: 33.93912535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000050ab43c93ff656c0a9cdee7f36f8404068041bd73ff656c04bb7802b34f8404010f39b783df656c08c4aea0434f84040f899c46a3df656c0ea60585936f8404050ab43c93ff656c0a9cdee7f36f84040
  bbox:
  - -91.8476465
  - 33.9390875
  - -91.8474986
  - 33.9391632
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001343 — Crow, Oscar, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1929 single-story Craftsman wood-frame house, novelty siding on brick piers, asphalt gable roof exposed rafters, no masonry chimneys, gable-end east front recessed porch on 2 box columns with balustrade, rectangular vent in pediment, central single-leaf entry flanked by 3/1 windows; north side 4 irregular 3/1 windows; south 2 windows; west recessed porch, door north flanked by pairs of 6/6, projecting porch roof on 4 turned posts. Photos in Text PDF viewed (front/sides). Garage/tool shed contributing, not modelled.

## Match decision

Chosen GERS `b3d6fc66-7045-409d-8816-846e4e7ea38d` v4, score 32.4, dist 7.6 m,
area 105.1 m², sources Microsoft ML Buildings. Chosen candidate idx1 score 32.4 dist 7.6m area 105.1m2, explicitly rejecting nearest idx0 (32.7/7.3m, 148.9m2 L-plan too wide for shotgun-like plan): chosen 13.3x8.0m E-W rectangle + ML height 5.0m matches gable-end-front single-story form. Margin negligible: identity_held.
Anchor = footprint ring vertex-mean (-91.84757255, 33.93912535), never the NRHP point
(-91.84743980699994, 33.93904271300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.3×8.0 m on footprint axes (u at -2°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos/secondary sources as flagged.
3. Refinement: bands, chimneys, porch/balcony/steps, signage bands as documented; lettering not modelled.

Eave 3.2m/total 5.2m single storey + gable, consistent ML height 5.0m. Palette from materials/evidence; colours not stated are inference, flagged above.
Unseen elevations follow documented rhythm. Mapillary checked where noted in evidence; not used unless stated.

## Judge reviews

# Judge — 92001343 Crow, Oscar, House

Scores: 4/4/4/3/3 = 3.6
Verdict: PASS
Largest discrepancy: Identity remains form-based between two near-tied candidates (chosen 105.1 m2 rectangle over nearer 148.9 m2 L-plan), so footprint confidence caps the score despite a faithful house form.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3). Independent judge, did not sculpt; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cache nomination evidence in cache-lincoln-fulton.

Evidence: Section 7 + Text-PDF photos viewed. Single-storey Craftsman gable-end front, recessed porch on two box columns with balustrade/steps, pediment vent, central entry flanked by windows, north four irregular windows, south two, west porch on four turned posts with rear door/window group, exposed-rafter brackets, no chimney — all present. Novelty siding rendered warm beige (colour undocumented) under dark asphalt roof. Regression/detail: regular square-ish windows, no spurious chimney/dormer/signage; west porch roof is heavier than photo but not a regression.

Re-verified 2026-12-31 by separate judge pass: candidate.gltf identical to rounds/stage-3.gltf, render sheet and cache Section 7/photos (or not-digitized placeholder where stated) re-checked; scores/verdict above stand. No sculpt.py edited.
