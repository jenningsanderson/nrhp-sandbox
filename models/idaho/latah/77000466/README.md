---
nrhp_ref: '77000466'
name: Memorial Gymnasium
state: idaho
county: latah
city: Moscow
address: University of Idaho campus
gers_id: bc0e5f93-c2ac-40d2-9f0a-a095269f6740
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.01365084137932
lat: 46.72649983793104
eave_height_m: 14.0
total_height_m: 24.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000466.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000466.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000466
sculpt: sculpt.py
anchor:
  lon: -117.01365084137932
  lat: 46.72649983793104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000587b8e7eea405dc06ad894d0025d4740e1197e81ea405dc00a37740ef95c4740155d7237e3405dc02179420af95c4740aa1c4938e3405dc070500cdaf55c47401b65fd66e2405dc0dc9035d9f55c474051059266e2405dc0214b30e6f85c47404caab69be0405dc08d8b59e5f85c4740160a229ce0405dc099f7938cf75c4740e81b2cf7dd405dc099f7938cf75c4740e81b2cf7dd405dc023fb7b84f55c4740246827dedc405dc023fb7b84f55c4740b927fededc405dc0bce1e3b8f85c47405a0ef450db405dc051a1bab9f85c4740256e5f51db405dc0f7216fb9fa5c4740fbc09f2bdb405dc0f7216fb9fa5c4740dd79e239db405dc0dcc7c0f0005d4740effe78afda405dc09a0645f3005d474037dcecb4da405dc058f7d912035d4740b36d6292db405dc07039a80e035d474030eb6a97db405dc009545ada045d4740b80d5993dd405dc0219628d6045d47400019dfbcdd405dc021c43afa045d4740d6236827de405dc0983c5409055d4740113c1977de405dc09eb70c93045d4740be0fac4fde405dc04bd356db035d47401db924bdde405dc04bd356db035d47401db924bdde405dc0d574e217035d4740a73517c9e8405dc0fef38f19035d4740a73517c9e8405dc0d518becf025d4740587b8e7eea405dc06ad894d0025d4740
  bbox:
  - -117.0143131
  - 46.7262426
  - -117.0133475
  - 46.7267162
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000466 — Memorial Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate);
no stage-4 (judge gate scores stage 3).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; nomination photos viewed)

1927-28 collegiate Gothic brick, outset 80ft memorial tower with corbelled Tudor-arched precast stone entry, stained glass with Tudor caps/tracery on buttressed tower three sides, frieze figures, octagonal bell tower rising 24ft above frieze, three-story gymnasium eight bays demarcated by modified buttresses, glazed tile inset panels, skylights, 160x108ft gym floor, pool lower level. Photo front from north: steep gabled gym, tall tower right of center.

## Match decision

Point-in-footprint, named Memorial Gym score110, 2680m2 complex outline; gym+tower modelled dominant, south pool/addition protrusions demoted. Chosen bc0e5f93-c2ac-40d2-9f0a-a095269f6740 v2, score 110.0, dist 0.0 m,
area 2680.4 m2. Anchor = footprint ring vertex-mean (-117.01365084137932, 46.72649983793104),
never the NRHP point (-117.01369258499994, 46.726446226000064).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain sash,
   dark glazing accent; arched/gothic only where documented).
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as
   documented; lettering not modelled; wall colour set via
   write_model texture/wall_color (baseColorFactor).

Heights eave 14.0 m / total 24.4 m from nomination form, documented
dimensions and photo proportion. Wall [0.52, 0.24, 0.18, 1], roof [0.34, 0.32, 0.31, 1],
accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is
silent; unseen faces kept plain/modest rather than invented grids.
Mapillary not used — NPS/SHPO text and photos were sufficient.

Stage-5 fix (judge 2.60, largest discrepancy: 80ft outset memorial tower with octagonal bell tower reduced to squat drum, 2680m2 complex outline includes pool/additions): documented heights restored - tower block to 17.1m frieze (56ft) with figure blocks, slender octagonal bell tower r2.7m rising 24ft above frieze to 23.2m, cone cap to 24.4m (80ft total, was 26.5m drum r4.6m); bell tower moved toward north face, arched openings on three sides; buttressed tower corners, stepped Tudor entry, stained glass on three sides; gym inset in too-big outline with eight buttressed bays, tall gothic windows and glazed-tile panels, south pool/additions demoted to low flat-roofed mass. Seated proud openings; wall baseColorFactor over light brick texture. FOOTPRINTS/anchor unchanged, footprintProblem: too-big. Candidate = `rounds/stage-5.gltf`; held pending re-judge.

## Judge reviews

Scores: 2/3/2/4/2 = 2.60
Verdict: HELD
Largest discrepancy: 80ft outset memorial tower with octagonal bell tower reduced to squat drum on low block; 2680m2 complex outline includes pool/additions
footprintProblem: too-big

## Independent re-judge (stage-5 candidate)

glTF height reaches 24.4m and buttressed gym bays/tall windows read, but at model scale the tower massing is buried beside the oversized gym/complex outline; too-big cap stands.

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Memorial tower/bell tower still reads as a low block with a small dark drum barely rising above the gym roof, not the dominant 80ft outset tower in the photo
footprintProblem: too-big
