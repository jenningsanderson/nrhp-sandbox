---
nrhp_ref: '82000362'
name: Hill, Matt N., Homestead Barn
state: idaho
county: valley
city: McCall
address: SE of McCall
gers_id: 1bc9168f-3c57-4aef-9292-833bbc65e447
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.058114
lat: 44.883708999999996
eave_height_m: 2.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000362.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000362.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000362
sculpt: sculpt.py
anchor:
  lon: -116.058114
  lat: 44.883708999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f4a3e194b9035dc02e3c2f151b7146406d7022fab5035dc02e3c2f151b7146406d7022fab5035dc09cdf30d120714640f4a3e194b9035dc09cdf30d120714640f4a3e194b9035dc02e3c2f151b714640
  bbox:
  - -116.058202
  - 44.883639
  - -116.057982
  - 44.883814
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000362 — Hill, Matt N., Homestead Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Frame basilica-plan barn 50x60 ft: 15-ft aisles either side of 20-ft centre nave, steeply sloping roof, pointed hay hood on north, corrugated metal replacing shingles, rock foundation, two windows east and three west (boarded), painted red. Photos (NE/SW): very steep metal roof planes down to low aisle eaves, horizontal siding, gable-end doors.

## Match decision

Chosen top candidate score 34.2, dist 5.8 m, area 335.7 m2, 17.3x19.3 m vs documented 15.2x18.3 m; margin over next (23.3, a small 58.5 m2 outbuilding, rejected on size).
Anchor = footprint ring vertex-mean (-116.058114, 44.883708999999996), never the NRHP point
(-116.05827616099998, 44.883674486000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.3x19.3 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 2.4 m / total 8.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.16, 0.12, 1], roof [0.38, 0.36, 0.35, 1], accent [0.42, 0.12, 0.09, 1], texture wood.
Gaps: Hay-hood exact profile from text/photo only; boarded window positions approximate. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Documented 50x60 ft (15.2x18.3 m) barn inset in oversize outline; basilica roof break at nave edges (u +/-3.05 m, 5.6 m) with lower aisle slopes to 2.4 m eaves and steep nave roof to 8.6 m; pointed north hay hood (small gable seated in north gable) replaces boxy pyramid block; rock foundation band; boarded windows plain dark. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 82000362 — Hill, Matt N., Homestead Barn

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Single-plane steep gable misses the basilica section: 15ft aisles either side of a 20ft nave should break the roof into upper nave and lower aisle slopes as in the NE photo; hay hood is a boxy pyramid-capped block, not the pointed north hood.
footprintProblem: none — 17.3x19.3m/335.7m2 vs documented 15.2x18.3m (50x60ft), score 34.2 at 5.8m; oversize noted, not merged/assumptive-capped

Two east/three west boarded windows and both gable doors match text exactly, low 2.4m eaves under 8.6m ridge read correctly in all four rotations, red wall/dark metal roof palette correct; rock foundation is a red accent band and wood texture is plain.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Basilica roof break (nave u +/-3.05 m at 5.6 m, aisle slopes to 2.4 m eaves, 8.6 m ridge) and pointed north hay hood now read correctly, but materials remain plain: red clapboard texture, untextured dark metal roof, and a grey band rather than rock foundation; documented 15.2x18.3 m barn is inset in the oversize 17.3x19.3 m outline.
footprintProblem: none — 17.3x19.3 m/335.7 m2 vs documented 15.2x18.3 m (50x60 ft), score 34.2 at 5.8 m; oversize noted, not merged/unsure/too-small-capped
Regression: No regression vs stage-3 (3/4/3/3/3): massing improved, mean still below 3.5 pass bar.
