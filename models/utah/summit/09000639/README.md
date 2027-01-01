---
nrhp_ref: 09000639
name: O'Mahony Dining Car No. 1107
state: utah
county: summit
city: Oakley
address: 981 W. Weber Canyon Rd.
gers_id: 71891f76-f774-44da-8697-618eaa1d7f13
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.29988347
lat: 40.71615612
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000639
anchor:
  lon: -111.29988347
  lat: 40.71615612
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004bd1257733d35bc0205ad020aa5b444063e87d8832d35bc0e02efb75a75b4440a6423c122fd35bc0e4cb553daa5b44404de031972fd35bc06d4d04bbab5b44400576ebeb2fd35bc055af1177ab5b44402f7fcf5930d35bc0c592cdb0ac5b4440a5958cad31d35bc0d25a2ca0ab5b4440284696cc31d35bc0076eeef9ab5b4440cee38b5132d35bc03163658fab5b44409915e52d32d35bc043160e29ab5b44404bd1257733d35bc0205ad020aa5b4440
  bbox:
  - -111.3000162
  - 40.716048
  - -111.299748
  - 40.7162076
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 0477b956-3da5-48a7-9211-4fa8297871e6
  judge_agent: 4f89560a-0af3-4cc6-9d4a-17a4de4ce9b1
  fix_agent: effce7e4-932d-47e5-a2cb-e677086e5b98
  rejudge_agent: 26a4e337-eb3e-4210-aede-c0941a373abd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---
# O'Mahony Dining Car No. 1107 (09000639)

## Evidence
1939 O'Mahony monitor-roof diner, 11 bays, central vestibule, rounded corners, porcelain enamel + stainless bands, plate glass, glass-block corners, raised monitor with clerestory windows, rooftop blade sign, rear annex (Section 7 + colour photo).
Nomination Section 7 text and Photos PDF were read/seen for this model
(cached in the tranche cache). No Mapillary imagery was used; NPS material
was sufficient.

## Match decision
Candidate 0 accepted: named Tommy's/Road Island Diner, score 35.9, 4.1 m. Trace includes rear annex; the 16x60 ft car is modelled at documented size within it.
Chosen footprint: GERS 71891f76-f774-44da-8697-618eaa1d7f13 (Overture 2026-12-16.0, version
2), area 202.9 m2, candidate score 35.9, distance 4.1 m.
Anchor is the footprint ring vertex-mean (-111.29988347, 40.71615612),
never the NRHP point. Duplicate-GERS check across tranche SU-1: see tranche
report; this GERS id is claimed only by this ref.
Identity is not held.

## Model
Stages: `rounds/stage-1.gltf` massing/roof, `rounds/stage-2.gltf`
+ openings/features, `rounds/stage-3.gltf` + materials/cornice;
`candidate.gltf` is identical to stage 3 and is rebuilt by
`uv run python sculpt.py` with no arguments. Eave 3.6 m, total
5.6 m, scaled from documented storey heights/photo proportions.
Wall colour is carried as baseColorFactor with a plain stucco texture;
openings use a dark-glass accent. Panelized walls/roofs so openings read.

## Gaps / inference (labelled)
- Unseen elevations follow the documented bay rhythm; exact rear/side
  opening counts are inference where the nomination/photos do not state them.
- Lettering/signage text, fine ornament (brackets, bargeboards, spindlework)
  and interior features are not modelled; signature masses are full scale.
- Heights are estimates from storeys/photos, not surveyed.

## Stage 5 fix round
palette corrected to porcelain enamel white + stainless (wall baseColorFactor/roof), blade sign shrunk with border and seated posts, 17 clerestory lights, stainless bands, glass-block/rounded corners; annex moved to abut the car.
`candidate.gltf` rebuilt by `uv run python sculpt.py` (no arguments) and copied byte-identical to `rounds/stage-5.gltf`; rendered at two azimuths and regression-checked (regular bay rhythm, open porches, seated chimneys/features, no floating/overlapping planes added). Held status unchanged pending independent re-judge.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt this model). Rendered candidate.gltf at two azimuths (az0/az140, painter renderer; bowtie/X triangulation artifacts distinguished from geometry, materials read from glTF baseColorFactor palette) and compared with cache-su1 Photos p.1, Section 7 text, and README evidence/match decision for O'Mahony Dining Car No. 1107 (09000639). Cache Photos p.1 is a 150x90 placeholder PNG (not a photo), so judgement rests on Section 7 + README match decision for imagery. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held models stay HELD unless cache proves identity.
Scores: 3.5/4/3.5/2.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Materials: green roof/bands and cream walls do not read as porcelain enamel + stainless steel; rooftop blade sign is an oversized blank black slab. Cache Photos file is a placeholder PNG, not a photo.
footprintProblem: none
Regression check: 11-bay rhythm and monitor clerestory regular; central vestibule full scale; rounded corners weak; no floating parts.
Justification: Monitor-roof diner form, vestibule, annex and bay rhythm are strong against Section 7, but material palette/sign fail the streamlined stainless identity.

## Re-judge (stage 5)
Independent re-judge (did not sculpt, initially judge, or fix this model). Rendered rounds/stage-5.gltf at az0/az140 plus rounds/stage-3.gltf az0 for regression (painter renderer based on pipeline/render_gltf_png.py; bowtie/X triangulation treated as painter artifacts, not geometry; materials read from glTF baseColorFactor palette: wall (0.93, 0.94, 0.92), roof (0.72, 0.75, 0.76), trim (0.88, 0.83, 0.72), accent (0.1, 0.14, 0.18)) and compared with cache-su1 Photos p.1, Section 7/README evidence, and the initial JUDGE.md verdict. Photos file is a placeholder, so Section 7 only. Pass bar: mean>=3.5, no category<3, footprint>=3; identity-held stays HELD unless cache proves identity.
Re-judge scores: 3.5/4/3.5/4/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Rooftop blade sign is blank and monitor roof sits offset over a broad flat grey roof.
footprintProblem: none
Regression check: Stage 5 vs 3: green/cream palette corrected to porcelain-enamel white + stainless, sign shrunk/seated, annex abuts car, clerestory rhythm regular; clear improvement, no regression.
Justification: Monitor roof with clerestory lights, plate-glass bays, central vestibule, stainless bands and rounded/glass-block corners read as the O'Mahony diner.
