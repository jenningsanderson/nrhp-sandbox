---
nrhp_ref: '83004225'
name: Stein, L. L., House
state: oklahoma
county: woodward
city: Woodward
address: 1001 10th St.
gers_id: 4ccb2ce9-f1d9-4aac-a9e7-f9ed89da3470
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.3934516
lat: 36.43685518
eave_height_m: 8.9
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004225.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004225.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004225
sculpt: sculpt.py
anchor:
  lon: -99.3934516
  lat: 36.43685518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004255f1eb2cd958c09e49f663ee374240d66718882fd958c0bcbec579ee3742405f1d119d2fd958c0543a58ffe7374240e834666d2ed958c0effe1df6e7374240ad78d9652ed958c0175eee38ea374240904e5df92cd958c0f3e32f2dea3742404255f1eb2cd958c09e49f663ee374240
  bbox:
  - -99.3935311
  - 36.4367664
  - -99.3933668
  - 36.4369652
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004225 — Stein, L. L., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): enlarged front sash behind regularized four column pairs, sidelights both floors, railed balcony over entry, enlarged Palladian gable dormer (arch + side lights), entablature, north five-sash/south windows, rear L leg fenestrated; addressing judge largest discrepancy (missing front fenestration/balcony/Palladian, blank rear leg).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1918 three-story brick neo-classical mansion (22 rooms, basement, fourth-floor ballroom), hip roof center gables, green mission-style tile shingles, single interior corbelled chimney behind north gable, Palladian window each gable, front eight white Ionic columns in pairs supporting roof extending to two-story porch, entablature surrounds house at roofline, front four sash windows (two/story) + single first / double second doors with sidelights opening to balcony over entry, flat brick arches first-floor windows, south six windows, north five sash + three stained-glass casements + basement windows, rear porch addition. Photo 1 viewed.

## Match decision

Chosen GERS `4ccb2ce9-f1d9-4aac-a9e7-f9ed89da3470` v4, score 35.1, dist 4.9 m,
area 252.5 m², sources Microsoft ML Buildings. score 35.1, dist 4.9m, margin 17.9; 14.7x22.0m L footprint = main block north + rear/south leg, modelled as such; front east to 10th St inferred.
Anchor = footprint ring vertex-mean (-99.39345160, 36.43685518), never the NRHP point
(-99.39332226399995, 36.43681197500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 8.9 m / total 12.8 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.48, 0.26, 0.21],
roof [0.3, 0.42, 0.36], accent [0.88, 0.86, 0.8], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 83004225 Stein, L. L., House

Scores: 3/2/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: front fenestration is largely missing behind the paired columns: four sash windows, double doors, balcony and Palladian gable window do not read, while the blank rear L leg dominates
footprintProblem: complex

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-83004225.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Green mission-tile hip roof, brick palette, chimney, dormer/gable and eight-column two-story porch concept are right. Columns are thin/paired but entablature, balcony railing, flat brick arches, sidelights and side window counts are weak or absent, and the rear/south leg is an unevidenced blank box. Regression/detail: restore regular sash/Palladian openings before adding ornament; keep the single chimney and avoid extra dormers.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3/4/3 = 3.10
Verdict: HELD
Largest discrepancy: front fenestration behind paired columns still weak: four sash windows, double doors, balcony and Palladian gable window barely read; rear L leg dominates
footprintProblem: complex
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Green tile hip, entablature, paired columns, chimney/dormer improved, rear-leg windows added. Regression vs stage-3: openings regular where present, single chimney kept, no extra dormers.
