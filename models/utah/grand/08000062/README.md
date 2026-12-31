---
nrhp_ref: 08000062
name: Apache Motel
state: utah
county: grand
city: Moab
address: 166 S. 400 East
gers_id: c2d48c0f-21e1-4cdd-8f33-b75fecf79614
overture_version: 2
status: held
lon: -109.54328638
lat: 38.570770120000006
eave_height_m: 6.4
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000062
anchor:
  lon: -109.54328638
  lat: 38.570770120000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000054cf38c3c3625bc073d30be31349434029ce5147c7625bc073d30be3134943406abddf68c7625bc0205ca6cb07494340aee98bcec3625bc04a7f2f850749434054cf38c3c3625bc073d30be313494340
  bbox:
  - -109.543421
  - 38.570542
  - -109.5431984
  - 38.5709194
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 2.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
---

# 08000062 — Apache Motel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Apache Motel (1954-55, c.1958 south extension), 166 S 400 East, Moab. Section 7 read; Photos PDF not digitized (1.9KB placeholder). Two-story 33-unit frame motel sheathed multi-color brick, orig. ~50x121ft rectangle long side to 400 East (east), low gable roof (orig. flat built-up) ridge parallel street, exposed rafter eaves, east facade 9 room doors/level paired + office, picture windows flanked casements with 5-light transom, turquoise/brown doors, south 2-story clapboard addition beige/turquoise. Pool house/pool/sign contributing, NOT modelled (matched building only).

## Match decision

Top candidate point-in-footprint, score 115.0, name 'Apache Motel' exact, 780m2 19x42m N-S rectangle converging 50x121ft+15ft extension. Margin over next (16.1) decisive.
Anchor = footprint ring vertex-mean (-109.54328638, 38.570770120000006), never the NRHP
point [-109.54331649299996, 38.57087804100007]. Footprint 780.2 m2, dist 0.0 m,
score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Apache Motel'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 6.4 m, total 7.6 m. Eave 6.4/ridge 7.6m two stories + low gable; Overture height 4.32m ML rejected as under-height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix (HELD judge round, largest discrepancy first): East bays re-spaced at ~3.57 m pitch: office bay (south, full-glass + sign band) + 9 lower unit bays, 9 upper; each unit turquoise door + dark picture window flanked by casements with transom band and vent, no overlap; turquoise restricted to doors (windows dark); south addition clapboard lines, doors, octagonal disc windows E/S, upper windows; invented balcony/walkway rail removed, exposed rafter tails added; brick darkened multi-tone. Regression/detail: two-story long rectangle/footprint fit retained. Saved `rounds/stage-5.gltf` = candidate; rendered and viewed. Pending independent re-judge (stage-6 gate); quality scores in JUDGE.md are the stage-3 scores, not updated.

## Judge reviews

# Judge review — 08000062 Apache Motel (Utah, grand)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 4/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint-fit: 5/5

Final scores: 4/2/2/2/5 = 3.00
Verdict: HELD
Largest discrepancy: East-facade room bays are overcrowded/overlapping: nine doors plus 1.8 m windows offset only ~1.6 m collide into teal bowtie shapes, with no office, picture-window/casement/transom composition, or paired-door rhythm legible. (Photos not digitized; judged on Section 7.)
footprintProblem: none

## Critique

- Two-story long rectangle, low gable ridge parallel to street and footprint fit (780 m2, 19x42 m vs ~50x121 ft + extension) are strong.
- South clapboard addition is a pale trim volume with windows only — no doors, beige/turquoise scheme, or distinction from the brick main block; exposed rafter eaves are token brackets.
- Multi-color brick renders pale tan, turquoise accent is applied to windows as well as doors, and an invented railed balcony/walkway slab projects from the east facade without Section 7 support.

## Fix instructions (next round)

- Re-space bays so each unit reads door + picture window flanked by casements with 5-light transom, paired as documented, plus a distinct office bay; stop window/door overlap.
- Give the south addition clapboard siding, doors and beige/turquoise colours; multi-tone the brick, restrict turquoise to doors, model exposed rafters, and remove or evidence-justify the balcony rail.

## Re-judge (independent, stage-5 candidate)

Independent re-judge (did not sculpt, fix, or previously judge this model), UT-4 HELD tranche. Rendered `candidate.gltf` (verified identical to `rounds/stage-5.gltf`) and `rounds/stage-3.gltf` from two azimuths with a z-buffer renderer, and compared against the cache-ut4 nomination Section 7 text/photos, the building README, and the prior JUDGE.md above. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Categories: massing/roof, openings/bays, features, materials/color, footprint-fit.

Re-judge scores: 4/3/2/3/5 = 3.40
Verdict: HELD
Largest discrepancy: The original balcony deck with three-pipe rail and two end metal stairs on the east facade (Section 7) are missing entirely, leaving upper room doors opening to air; west elevation shows invented window rows instead of the documented six unit doors per level.
footprintProblem: none

- Text-only judgement (photos not digitized): east bays now read at even pitch — office/full-glass bay plus nine unit bays per level, turquoise doors, dark picture windows with casements/transom band/vent, no overlap; octagonal addition windows and beige clapboard south addition present.
- Brick is flat reddish-brown rather than multi-color, exposed rafter tails are token dots, and turquoise is absent from rafters/soffits/fascia and window sash where Section 7 specifies it.

Regression check: Stage-3 to stage-5: bay-spacing/materials improvement, but a feature regression — stage-3 had a balcony/walkway (wrongly called invented in the prior critique; Section 7 says original) and stage-5 removed it. East bay rhythm itself did not regress.
