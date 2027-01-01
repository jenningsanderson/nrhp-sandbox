---
nrhp_ref: '89001212'
name: Carter, Leonard, House
state: georgia
county: wayne
city: Jesup
address: 311 S. Wayne St.
gers_id: 8b111605-1b30-441b-a257-38ddb1a3038a
overture_version: 2
status: finished
held_reason: null
lon: -81.88212467
lat: 31.600448
eave_height_m: 7.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001212.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001212.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001212
sculpt: sculpt.py
anchor:
  lon: -81.88212467
  lat: 31.600448
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000093516518777854c0c09657aeb7993f40d0d1aa96747854c023d74d29af993f406669a7e6727854c062f6b2edb4993f40e256410c747854c06c088ecbb8993f400c040132747854c0664b5645b8993f405396218e757854c0f9f884ecbc993f4093516518777854c0c09657aeb7993f40
  bbox:
  - -81.882269
  - 31.600329
  - -81.882013
  - 31.600539
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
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

# 89001212 — Carter, Leonard, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

2.5-story frame Queen Anne house with Neoclassical features, asymmetrical massing, turret, wrap-around porch with gazebo corner, corbeled brick chimneys, decorative asphalt shingle roof, bay windows, fishscale shingles, Ionic porch columns, wide entablatures, elaborate cornices, stained-glass transoms, heart-pine weatherboard, red brick foundation. Photos 2-3 viewed (front portico, round gazebo porch left).

## Match decision

Chosen GERS `8b111605-1b30-441b-a257-38ddb1a3038a` v2, score 90.0, dist 0.0 m,
area 267.2 m², sources OpenStreetMap, Microsoft ML Buildings, margin 77.9.
score 90.0 point-in-footprint, dist 0, area 267.2 m2, margin 77.9; outline 20.5x13.8 m incl. porch/turret zone.
Anchor = footprint ring vertex-mean (-81.88212467, 31.60044800), never the NRHP point
(-81.88212872599996, 31.600470398000027).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -44.7°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 7.6 m / total 13.5 m. Eave 7.6m/ridge 11m/turret cone 13.5m from 2.5-story, 12 ft ceilings; Overture height 4.67m rejected.
Palette WALL [0.88, 0.84, 0.74, 1] / ROOF [0.3, 0.29, 0.28, 1] / ACCENT [0.55, 0.3, 0.24, 1],
texture clapboard, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 89001212 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: front composition in Photos 1/3 (round gazebo porch, central pedimented portico, second-story balcony, four-window right bay) is not legible; the turret cone and wrap-porch roof dominate instead
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

2.5-story frame mass with turret, wrap-around porch with gazebo corner, cross gable/hip roof, corbeled chimneys, entry portico on columns and regular sash windows are present in kind, and identity is secure (score 90, point-in, 267.2 m2 incl. porch/turret zone). Against Photos 1-4 the upper balcony, fishscale shingles, wide entablatures/elaborate cornices and stained-glass transoms are absent or generic bands, porch columns are plain, windows render in the brick-red accent rather than sash/trim colour, and front/porch orientation is inferred. Cream weatherboard/dark shingle palette is otherwise plausible.
Regression/detail check: windows regular, turret cone is a turret roof not a spire/statue, three chimneys present, no signage invented. Stage-3 porch/gazebo/portico additions are evidence-based but over-merge into one roof mass; simplify to readable front elements.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 3/4/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: turret cone and dark roof mass still dominate the side render and fishscale shingles/stained-glass transoms/red-brick foundation are generic or lost to the dark accent palette
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Stage-5 fix verified vs Photos 1/3: round gazebo porch left, central pedimented portico on Ionic columns, second-story balcony with rail/columns/entablature over the four-window right bay, wrap porch, fishscale gable band, corbeled chimneys, turret, regular sash windows now dark rather than brick-red. 2.5-story Queen Anne/Neoclassical massing and cream weatherboard/dark shingle palette read correctly; identity secure (score 90, point-in, footprint incl. porch/turret zone). Front orientation remains inferred and elaborate cornices are simplified bands.

Regression/detail check: Regression vs stage-3: balcony/portico/gazebo emphasis is photo-based and front elements are now separable, windows regular, turret cone is a turret roof not a spire/statue, three chimneys present, no signage invented.
