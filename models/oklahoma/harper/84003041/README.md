---
nrhp_ref: '84003041'
name: Harper County Courthouse
state: oklahoma
county: harper
city: Buffalo
address: Elm, Maple, 1st, and 2nd Sts. SE
gers_id: 25586311-443a-4409-9629-b9341f20f3ec
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.62857639
lat: 36.83294494
eave_height_m: 10.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003041.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003041.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003041
sculpt: sculpt.py
anchor:
  lon: -99.62857639
  lat: 36.83294494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000003049658a39e858c0f5f983dca06a4240acebab063ce858c0cb7ad6daa06a42407500c45d3de858c037bbffd9a06a42404c81165c3de858c064c8563c9a6a42407d2bc88539e858c08d47043e9a6a4240488b338639e858c0da0c26b49b6a4240b36f383d39e858c0da0c26b49b6a4240482f0f3e39e858c043273a819f6a424066e9f98939e858c0ae6763809f6a42403049658a39e858c0f5f983dca06a4240
  bbox:
  - -99.6287455
  - 36.8328319
  - -99.6284936
  - 36.8330341
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003041 — Harper County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1927 three-story red-brick Plains Commercial courthouse 75x50 ft, wide concrete banding above first level, concrete entablature, paired Ionic pilasters bracketing central second/third windows, brick partial attic, centered recessed entrance with broken pediment on scrolled brackets and carved escutcheon; photo shows flat parapet, regular bays, flagpole.

## Match decision

Chosen GERS `25586311-443a-4409-9629-b9341f20f3ec` v2, score 112.1, dist 0.0 m,
area 485.4 m², sources OpenStreetMap, Microsoft ML Buildings, name Harper County Court.
point-in-footprint named 'Harper County Court', score 112.1, area 485 m2, 22.3x22.4 m vs nomination 22.9x15.2 m (merged/annex depth); sheriff candidate adjacent rejected.
Anchor = footprint ring vertex-mean (-99.62857639, 36.83294494), never the NRHP point
(-99.62855816599995, 36.83300317100003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.3×22.4 m block (centre offset 1.32,-3.84 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 10.2 m / total 11.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): flat parapet cap, Ionic pilasters, broken pediment+escutcheon, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 84003041 Harper County Courthouse
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/2/2 = 2.2
Verdict: HELD
Largest discrepancy: footprint 22.3x22.4m merged/annex depth vs 75x50ft courthouse; flat parapet renders as dark hip slab, red brick pale, Ionic pilasters/broken pediment/escutcheon barely read
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-story regular bays and named point-in identity are strong, but concrete banding/entablature, brick partial attic and recessed entrance hierarchy are lost.
Regression/detail check: Windows regular paired, flagpole absent, no spurious dormers/chimney; pediment detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: footprint 22.3x22.4m merged/annex depth vs 75x50ft courthouse; flat parapet renders as dark hip slab, red brick pale, Ionic pilasters/broken pediment/escutcheon barely read
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (flat parapet cap, Ionic pilasters, broken pediment+escutcheon, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
