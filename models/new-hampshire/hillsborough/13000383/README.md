---
nrhp_ref: 13000383
name: Hillsborough Mills
state: new-hampshire
county: hillsborough
city: Milford
address: 37 Wilton Rd.
gers_id: 259219cc-3ffa-427f-8368-8381d4f3cfb5
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (hillsborough-1): assumptive fragmented-complex,
  four strips 42-58m from NRHP point, no single defensible footprint, footprint fit
  2 (JUDGE stage-5 re-judge)'
lon: -71.72159975625
lat: 42.8405884
eave_height_m: 11.0
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000383
sculpt: sculpt.py
anchor:
  lon: -71.72159975625
  lat: 42.8405884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010a5074f32ee51c01a52a0aa9d6b4540f2d313f131ee51c00ad00028906b4540355948652fee51c0337dc04d906b45401d8aa7c32fee51c0d9be36d19d6b454010a5074f32ee51c01a52a0aa9d6b4540
  bbox:
  - -71.7220415
  - 42.8402612
  - -71.7211327
  - 42.8409187
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (hillsborough-1): assumptive fragmented-complex,
    four strips 42-58m from NRHP point, no single defensible footprint, footprint
    fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13000383 — Hillsborough Mills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS Text+Photos(1p): Hillsborough Mills, main mill 1866 3-story flat-roof brick 180x50ft facing south, central 4-story tower, 8 bays arched windows either side, corbelled cornice, parapet ends, segmental arches granite sills; c.1880+c.1915 west additions 2-story 16+12 bays low gable bracketed eaves; ancillary machine shop/engine room/boiler house east/south, blacksmith/annex. Mapillary pano (Lanka6359, CC BY-SA) viewed brick mill behind trees.

## Match decision

assumptive fragmented-complex: four adjoining N-S strips 916f95b2/259219cc/3baca964/c62c4927 scores30 dist42-58 areas435-581 form one 74x73m complex south of NRHP point at 37 Wilton Rd; no single defensible footprint, modelled main mill+west additions+ancillary across strips, primary GERS nearest 259219cc; identity_held. Anchor = footprint ring vertex-mean (-71.72159975625, 42.8405884), never the NRHP point [-71.72196896827255, 42.841115298035085].
Primary GERS `259219cc-3ffa-427f-8368-8381d4f3cfb5` v4, score 30.0, dist 42.2 m, area 570.8 m².

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s)/tower/roof form per evidence (u at 0°).
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, tower/spire detail as documented; lettering not modelled.

Heights eave 11.0 m / total 16.0 m from story count and photo proportion.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
5. Stage-5 fix (judge HELD 3.20, complex): re-proportioned to documented dimensions -- main mill 55x15m (180x50ft) with 8 arched bays either side of a central 4-storey tower, west additions as two parallel ranges of 16 and 12 bays with bracketed eaves (was ~36m main block, 14 bays); ancillary/blacksmith ranges retained. Regression/detail check: bay counts/dimensions verified in script and model bounds (79.8x64.7m complex, 15.6m tower); render timed out under parallel load. Identity remains assumptive fragmented-complex; awaiting re-judge.

## Judge reviews

# Judge review — 13000383 Hillsborough Mills
Judge agent: 99c0f58b-31e5-4407-a48d-296bf80c8941
Final scores: 3/4/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Re-proportion to documented dimensions: main mill 180x50ft (55x15m) with central tower, west additions 16+12 bays; current main block is only ~36m.
footprintProblem: complex
Assumptive fragmented-complex match across four strips (42-58m from NRHP point); no single defensible footprint, identity held.
Brick arched-window rhythm, corbelled cornice band, flat main roof and bracketed west-addition eaves capture mill character.
Tower is a shallow wide slab rather than a central 4-storey tower; ancillary blocks are placed by strip geometry, not documented plan.
West addition bay count (14) contradicts documented 16+12 bays; south main bays split 8+8 around tower is correct in count.
Materials brick/granite-sill accent are right, but footprint/complex fit is below bar.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/2 = 3.40
Verdict: HELD
Largest discrepancy: Identity/footprint remains assumptive fragmented-complex (four strips 42-58 m from the NRHP point, no single defensible footprint); central tower also reads as a low roof slab in render rather than a prominent 4-storey tower.
footprintProblem: complex
Improvement vs prior 3.20: re-proportioned to documented dimensions — main mill 55x15 m (180x50 ft) with 8 arched bays either side of the central tower, west additions as parallel 16- and 12-bay ranges with bracketed eaves (was ~36 m main block, 14 bays).
Regression check vs stage 3: bay counts/dimensions verified in script and bounds (79.8x64.7 m complex, 15.6 m tower), arched-window rhythm regular, corbelled cornice retained; ancillary ranges still placed by strip geometry, not documented plan.
Held on footprint fit <3 despite correct documented proportions.
