---
nrhp_ref: '73000513'
name: Greenbank Historic Area
state: delaware
county: new_castle
city: Marshallton
address: Greenbank Mill Rd., N of jct. of DE 41 and DE 2
gers_id: 3d92342c-85b7-4664-a23f-d4e40b197cc1
overture_version: 2
status: held
lon: -75.63273787333334
lat: 39.74006523333333
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000513.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000513.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000513
anchor:
  lon: -75.63273787333334
  lat: 39.74006523333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000007e9a498a7ee852c052729879bcde43408e0d38a682e852c07149c44abbde4340e7b45d5782e852c0019a52a8b8de4340367282db7fe852c024cc5944b9de4340548b2da97fe852c0438f183db7de4340bf89d7ab7ee852c025a47f93b7de4340d7b49c957ee852c049aeac7eb6de4340a83638117de852c02bc313d5b6de43405bde0b827de852c0c4ebfa05bbde43405b6bde277de852c0faa29817bbde4340ae974b4f7de852c0c313d5b6bcde4340a2bb7f877de852c05ed89aadbcde434055f0259e7de852c0631f09a0bdde4340666f84a07ee852c058b9066cbdde43407e9a498a7ee852c052729879bcde4340
  bbox:
  - -75.6329742
  - 39.7399443
  - -75.6326335
  - 39.7401619
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000513 — Greenbank Historic Area

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1,3 viewed (mill p.1; Philips House p.3 across road, NOT modelled - complex). Quoted: 'main mill building measures 50' by 39', and stands 2 1/2 stories high. A shed-roofed porch at the northeast corner provides access'; 'small office wing, one story high with a loft, has been added on the north'; 'roof ... covered with wooden shingles. A simple box cornice'; 'first story, in the stone foundation'. Philips House: 'stone structure ... 2 1/2 stories ... five-bay' - excluded, separate building across Greenbank Road.

Identity confidence: confident — exact/near-exact Overture name "Greenbank Mill", top candidate score 104.9, dist 0.0 m, area 395.3 m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.59 'Greenbank Mill'"], sources ['OpenStreetMap', 'Microsoft ML Buildings']. Match decision: accept top candidate (score >= 34); no reassignment. NRHP point [-75.63266532399996, 39.74009046900005] (never the anchor). Anchor = footprint ring vertex-mean (-75.63273787333334, 39.74006523333333), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Matched Greenbank Mill only: main 2.5-storey clapboard mill block with steep gable, lower office/side wing and south shed extension filling merged footprint; Philips House and bank barn flagged unmodelled.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands, chimneys/dormers/porches as documented.

Heights: eave 7.0 m, total 10.6 m. Mill eave 7.0/ridge 10.6 m from 2.5-storey 50x39 ft text + photo; Overture height 4.09 m is far below ridge, not used.
Uncertainties: unseen elevations follow documented bay rhythm; footprint_problem=merged — merged/oversize footprint portions are modelled as lower inferred wings/extensions and flagged, not asserted as nomination fabric. Status held pending independent judge.

## Stage 5 (fix tranche NF3)
Judge largest discrepancy: merged additions overwhelmed the mill; the documented small north office wing had become a second large gabled block plus shed ranges, and main depth was short of 39 ft. Fix: main mill deepened to the documented 50x39 ft (15.2x11.9 m, eave/ridge unchanged); office wing rebuilt small (4.6 m wide, one storey eave 3.2 m + loft gable to 5.2 m, door/window below, loft window in gable); remaining merged-footprint fabric reduced to low one-storey shed ranges (eaves 2.4-2.6 m) with single sparse window rows; stone foundation base differentiated in dark accent below the clapboard, box cornice kept; shed porch moved toward the office/northeast end of the long facade with door/steps aligned; gable loft window and gable-end chimney added per photo. Regular 4-bay mill windows preserved. Rendered and viewed vs photo: mill is now the dominant volume, office and sheds subordinate. candidate.gltf copied byte-identical to rounds/stage-5.gltf (cmp verified).

## Judge reviews

# Judge review — 73000513 (tranche NJ6, separate critical judge)

Final scores: 2.5/3.0/2.5/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Merged additions overwhelm the mill; documented small north office wing becomes a second large gabled block plus shed ranges.
footprintProblem: merged

Identity confidence: Confident for Greenbank Mill: point-in-footprint, Overture name 'Greenbank Mill', score 104.9; Philips House correctly excluded.

Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: main steep-gable mill approx. 50 ft long, but depth short of 39 ft and additions dominate. Openings: regular small 4-bay mill windows both floors; gable/office openings sparse and porch/door placement only approximate vs NE shed porch in photo. Features: shed porch and box cornice band present; stone first-storey/foundation not differentiated. Materials: pale clapboard/dark shingle roof correct. Footprint: merged, much modelled volume is inferred non-mill fabric.
Evidence: README.md + sculpt.py read; cached nomination Text/Photos in cache-NC7 viewed; candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ6/73000513.png and viewed. Pass bar mean >=3.5, no category <3, footprint >=3.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Low invented shed ranges still occupy much of the merged footprint and foreground, and most mill windows on the porch facade do not read in the render (only one upper window visible).
footprintProblem: merged
Justification: Stage-5 fix partly addressed the largest discrepancy: mill deepened to documented 50x39 ft and is now the dominant steep-gable volume, office wing rebuilt small one-storey-plus-loft, stone base band and box cornice present, shed porch toward the office end, gable loft window/chimney added; pale clapboard/dark shingle roof correct. But two one-storey shed ranges remain large invented fabric filling the merged footprint, porch/door placement remains approximate vs the documented northeast-corner porch, and regular 4-bay windows in script largely fail to read on the rendered facade, so openings/features/footprint stay below bar. No bay-rhythm regression vs stage 3; additions clearly reduced. Identity confident for Greenbank Mill: point-in-footprint, Overture name 'Greenbank Mill', score 104.9; Philips House correctly excluded. candidate.gltf byte-identical to rounds/stage-5.gltf (cmp verified); rendered to judge-scratch-NR3/73000513.png and viewed vs cache-NC7 nomination photos.
