---
nrhp_ref: '100012120'
name: Hotel Bunyan
state: kansas
county: meade
city: Fowler
address: 211 Main Street
gers_id: 950c069d-3604-4337-b464-56a38a165d3e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; form inference flagged, re-sculpt
  when digitized
lon: -100.19585343
lat: 37.37964198
eave_height_m: 6.9
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012120
sculpt: sculpt.py
anchor:
  lon: -100.19585343
  lat: 37.37964198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000ea9fd31880c59c03416a8209ab042401acae42f880c59c029f85c5c99b042403c212a438b0c59c0a042644799b0424018a76b378b0c59c0313d06d094b042401a715c21870c59c0cc2fdeea94b0424032ca332f870c59c0db125e279ab042400ea9fd31880c59c03416a8209ab04240
  bbox:
  - -100.1959999
  - 37.3795414
  - -100.1957477
  - 37.3797044
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; form inference flagged, re-sculpt
    when digitized
  sculptor_agent: 06a96b1a-5fc6-4cf2-8952-8ab3995a5478
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012120 — Hotel Bunyan

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

WEAK: NPS Text/Photos not digitized (placeholder PNG returned); web summaries of City of Fowler/KSN restoration photos describe two-story white clapboard, wraparound porch with white columns, upper cornice, built 1906. Mapillary 300 m: 0 panoramas. No nomination Section 7 available.

1906 hotel (period of significance 1906-1921, listed 2025-08-12), two-story white clapboard building with wide wraparound front porch on white columns and upper cornice, per City of Fowler / KSN restoration photo summaries found by web search. NPS nomination Text/Photos PDFs return placeholder (not digitized); Kansas SHPO minutes confirm owners/criterion only. Mapillary: no panoramas within 300 m. Roof form, bay count and porch orientation are INFERENCE flagged in README.

## Match decision

Chosen 950c069d-3604-4337-b464-56a38a165d3e v4, score 90.0 point-in-footprint, dist 0.0 m, area 348.4 m2, margin 77 over Fowler Bank 131 m away. Identity confidence high; form details low-confidence inference.
Anchor = footprint ring vertex-mean (-100.19585343, 37.37964198), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0.8°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: bands/cornices, porch/stair/columns, foundation as documented; lettering not modelled.

Heights eave 6.9 m / total 9.3 m. Eave 6.9m/total 9.3m: two storeys, Overture height 5.95m as lower bound; roof pitch inferred, flagged.
Palette wall [0.92, 0.9, 0.85, 1], roof [0.35, 0.33, 0.32, 1], accent [0.2, 0.24, 0.3, 1], texture siding.
Gaps/inference: Roof form (hip), bay rhythm, porch orientation (south+east) and chimney are inference from photo summaries + footprint, NOT nomination evidence. Re-sculpt when nomination digitizes.

## Fix round (stage 5)

Invented chimney removed; foundation band neutralised. Roof form (hip), bay rhythm and south+east porch orientation remain explicitly flagged inference - nomination Text/Photos still not digitized, so form cannot be verified this round; re-sculpt/re-judge when nomination digitizes. Identity (point-in-footprint, score 90) unchanged.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 100012120 Hotel Bunyan (independent judge, did not sculpt)

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof form (hip), bay rhythm, south+east porch orientation and chimney are inference without nomination evidence — Text/Photos PDFs are not digitized — so the model's identifying form is unverified.
footprintProblem: none

Evidence checked: Placeholder Text/Photos PDFs in cache-ks1-3 (not digitized), README's web-summary evidence (two-storey white clapboard, wraparound porch on white columns, upper cornice, 1906); candidate.gltf render. Wall colour is carried by texture.
Critique: Massing/roof 3 — two-storey L-plan block rooted in footprint, but hip roof and NE wing roof are guessed. Openings/bays 3 — regular inferred fenestration, no evidence for counts. Features 3 — wraparound porch with columns, cornice and steps match the summary; porch orientation and chimney invented. Materials/color 3 — white siding/trim specified, dark porch roof unverified. Footprint fit 4 — point-in-footprint, score 90.0, clear margin; identity confident even though form is not.
Regression/detail check: Windows regular with no overlapping complexity; chimney is an invented silhouette detail and should be removed or evidenced; no faked signage. Re-judge after nomination digitizes.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Roof form, bay rhythm and porch orientation remain inference without nomination evidence (Text/Photos not digitized), so identifying form is unverified.
footprintProblem: none

Re-judge (independent, did not sculpt/fix): stage-5 render, placeholder PDFs cache-ks1-3, web-summary evidence in README. Invented chimney removed and foundation neutralised, curing the silhouette defect, but no new evidence verifies hip roof/fenestration/porch orientation. Identity/footprint strong (point-in-footprint, score 90). Regression/detail: windows regular, no overlap, no invented chimney/signage/dormers now; re-judge when nomination digitizes.
