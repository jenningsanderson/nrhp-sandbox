---
nrhp_ref: '04000442'
name: Darling, J.R., Store
state: vermont
county: Caledonia
city: Groton
address: 284 Scott Highway
gers_id: 9d59d149-e318-449f-9ff5-09c2c7c3736e
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix lands:
  ground-floor side windows, five rear-ell lower doors, entrance ell on mid-east facade, hip-roofed railed
  2nd-story porch, shallow post-fire roof pitch. Remaining: storefront front reads mostly blank with a
  dark door (plate glass/transom not legible), long ell/garage walls blank, garage roof hipped where photos
  show gable, cornice/string-course detail token.'
lon: -72.19470668333334
lat: 44.210586750000004
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000442
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Stage-5 fix lands:
    ground-floor side windows, five rear-ell lower doors, entrance ell on mid-east facade, hip-roofed
    railed 2nd-story porch, shallow post-fire roof pitch. Remaining: storefront front reads mostly blank
    with a dark door (plate glass/transom not legible), long ell/garage walls blank, garage roof hipped
    where photos show gable, cornice/string-course detail token.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: none for chosen footprint; NRHP locator point erroneous, anchor is footprint vertex-mean
sculpt: sculpt.py
anchor:
  lon: -72.19470668333334
  lat: 44.210586750000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000525f3bbd770c52c04b9ccbc3f81a46403f613f7a790c52c0d73b9281f21a4640bde47ff2770c52c0312b6fa2f11a4640f9307bd9760c52c059b21996f51a464013f81e89720c52c024ed461ff31a4640b4098be5710c52c0dc06ff6cf51a4640525f3bbd770c52c04b9ccbc3f81a4640
  bbox:
  - -72.1949144
  - 44.2104991
  - -72.1944517
  - 44.2107167
publishable: false
---

# 04000442 — Darling, J.R., Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Large 2-story gable-front L-plan mixed-use store (c.1895), 3x4-bay main block, 1-story entrance ell mid-east facade, large 2-story rear ell extending east, 1-story garage addition at east end (Section 7).
- White clapboards, standing-seam metal roof, granite/concrete foundation, 2/2 sash, moulded cornices/cornice returns and string course; three chimneys.
- c.1914 storefront: plate-glass windows flanking recessed door, hip-roofed 2nd-story porch above with turned posts. Photos 1-2 show store front and rear ell.

## Match decision

reassigned-confident: named footprint 'J. R. Darling Store' 9d59d149; NRHP point is 201.5m north of it (point error), L-plan and name converge. Chosen 9d59d149-e318-449f-9ff5-09c2c7c3736e score 19.1, dist 201.5m,
area 374.1m2, Overture height 5.129833221435547, name 'J. R. Darling Store',
evidence ["name-sim 0.76 'J. R. Darling Store'"]. Anchor = footprint ring vertex-mean
(-72.19470668333334, 44.210586750000004), never the NRHP point [-72.19420894299998, 44.21247801900006].
Footprint problem: none for chosen footprint; NRHP locator point erroneous, anchor is footprint vertex-mean.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.0m from 2 stories + photos; Overture height 5.1m is ML under-read, not used.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.1 (massing/roof 3.0,
openings/bays 2.5, features 3.0, materials/color
3.5, footprint fit 3.5). Largest discrepancy:
Main-block ground-floor side walls are blank (only upper windows modelled) and the rear ell's five documented lower doors are replaced by a uniform six-window rhythm; the 1-story entrance ell is a narrow 1.5m box on the wrong face, the second-story porch is a flat slab with no hip roof or railing, and the main roof is steep where Section 7/photos show the shallow post-1980-fire pitch. Identity: reassigned-confident: named footprint 'J. R. Darling Store' 9d59d149; NRHP point is 201.5m north of it (point error), L-plan and name converge. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Main-block ground-floor side windows added; rear ell's five documented lower doors modelled as doors on its south face (upper sash rhythm kept); 1-story entrance ell moved out of the main block onto the mid-east facade with its own gable and door; second-story storefront porch given a hip roof, balustrade, turned posts with collars and brackets; main/ell/garage roof pitches lowered to the shallow post-1980-fire pitch in Section 7/photos; recessed storefront door and plate glass kept with transom band; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
