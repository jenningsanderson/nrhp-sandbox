---
nrhp_ref: 98000610
name: Little Estate
state: colorado
county: arapahoe
city: Cherry Hills Village
address: 1 Littleridge Ln.
gers_id: 86116c86-6457-4fb8-8826-e6d377fc3d5b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.96997577500001
lat: 39.64913142777778
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000610.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000610.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000610
sculpt: sculpt.py
anchor:
  lon: -104.96997577500001
  lat: 39.64913142777778
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002500000073744B61143E5AC0C0B2D2A414D34340EABE524C143E5AC0FCD0BB6713D343408A880739143E5AC0A962CF4312D34340CC498336143E5AC080B50F1E12D343403D789219143E5AC0FD32182312D3434008C1F407143E5AC045B7031A11D343401416269D123E5AC0625AE55311D34340A9030FC2123E5AC02C836A8313D34340F1113125123E5AC09DF6949C13D3434026C9CE36123E5AC067AF88AB14D3434009821145123E5AC03D30DBA914D343406EBD4B4E123E5AC0542AF23515D34340D3E17C45123E5AC07EA99F3715D34340DF196D55123E5AC0C5B1892716D3434097DD38CE123E5AC0FB3A151516D34340DEE8BEF7123E5AC01DC3088618D343402C27463B133E5AC08E08217B18D34340731BC352133E5AC0CF9552E119D34340B50A5174133E5AC0BD5873DB19D343407FAFD7AA133E5AC0157E5F121DD3434067817687143E5AC03FCFFAEF1CD34340493AB995143E5AC080A4E3C51DD343407E78F1D9153E5AC009FEB7921DD343404EC642BE153E5AC0D44C52F41BD343401899DB18163E5AC0F2930FE61BD343400D1CD0D2153E5AC0BEA662BE17D34340546F0D6C153E5AC0CADE52CE17D34340484E266E153E5AC0CA0C65F217D3434037CC2B32153E5AC02F489FFB17D34340788DA72F153E5AC0475C5BD317D34340785F950B153E5AC0C4D963D817D34340BAF2FEE4143E5AC0487C389215D3434072439D03153E5AC0CBFE2F8D15D34340846973F7143E5AC0251C1FD214D343409C7D2FCF143E5AC0CC18D5D814D34340E95F92CA143E5AC01FBB0B9414D3434073744B61143E5AC0C0B2D2A414D34340
  bbox:
  - -104.9700987
  - 39.6489594
  - -104.9698575
  - 39.6493461
publishable: false
footprint_problem: reassigned
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000610 — Little Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: Tudor two-story gabled reddish-brown brick main 31x65ft + one-story north wing 27x60ft, stone gable returns, half-timber dormers/gables, intersecting gables.

## Match decision

reject nearest 63m2 garage; chosen 484m2 score19 dist21m size convergence flagged.
Chosen GERS `86116c86-6457-4fb8-8826-e6d377fc3d5b` v2, score 18.9, dist 21.1 m,
area 484 m², margin 0.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.8682379722595215, name None, evidence ['dist 21.1m'].
Anchor = footprint ring vertex-mean (-104.96997577500001, 39.64913142777778), never the NRHP point [-104.96988293699997, 39.64951064300004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.8×17.7 m block (u at -84.2°, front +v), gable_u roof, 2 stories.
2. Openings/features: 6 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 10.2 m — candidate 4.9m below eave; form-based.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 98000610 Little Estate (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2/3.5/3 = 2.80
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: one-story north wing absorbed at full two-story height; Tudor intersecting gables, half-timber dormers/gables and stone returns absent
footprintProblem: reassigned — garage rejected, size-convergence candidate
