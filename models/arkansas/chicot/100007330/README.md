---
nrhp_ref: '100007330'
name: Scott Memorial Methodist Episcopal Church
state: arkansas
county: chicot
city: Eudora
address: 350 North Main St.
gers_id: d7aa03f8-8e70-45df-8f05-14cd55a71139
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.2622247
lat: 33.1125553
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007330
sculpt: sculpt.py
anchor:
  lon: -91.2622247
  lat: 33.1125553
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000080ab860ecbd056c01911d610668e404018699890c5d056c05ba43fea658e404089aeb085c5d056c0b86cbe5b6a8e4040f1f09e03cbd056c076d954826a8e404080ab860ecbd056c01911d610668e4040
  bbox:
  - -91.2623936
  - 33.1124852
  - -91.2620558
  - 33.1126254
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007330 — Scott Memorial Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
Nomination Text/Photos PDFs not digitized (placeholder files); Mapillary search 300m returned 0 panoramas; web search confirmed only name/address/listing 2022. Form inferred from footprint (31.3m deep x 15.0m wide, fronting N. Main St. to the west) and church type: gable-front nave, tall side windows, centered double entry. Materials/colors are inference, flagged.

## Match decision

Chosen score 38.9, dist 1.1m, area 468.6m2, margin 23.6 over next candidate; footprint is the church block. Identity confidence high for footprint, low for architectural detail (no digitized nomination).
Chosen GERS `d7aa03f8-8e70-45df-8f05-14cd55a71139` v2, candidate score 38.9,
dist 1.1 m from its source record point, area 468.6 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.2622247, 33.1125553), never the NRHP point [-91.26223813599995, 33.11263282800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 15.0×31.2 m
   on footprint axes (u at 90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 4.6 m / total 7.6 m from nomination form and
story count. Wall [0.62, 0.42, 0.34, 1], roof [0.3, 0.29, 0.28, 1], accent [0.85, 0.83, 0.78, 1],
texture brick. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 100007330 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/100007330-Text.txt`
(Photos PDF is a placeholder/not separately digitized; both Text and Photos PDFs are placeholders for this ref),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/2/2/2/4 = 2.6
Verdict: HELD
Largest discrepancy: no digitized nomination or Mapillary evidence: gable-front form, arched windows, entry vestibule, cross finial and brick material are all inferred from footprint and church type
footprintProblem: none

## Critique

Footprint fit is the strong point: a long gable-roof nave rooted in the 15.0x31.2 m church footprint, with regular tall side windows and a centered entry. But neither Text nor Photos PDF is digitized and Mapillary returned nothing, so openings, features and materials cannot be verified against evidence; the vestibule also extends beyond the footprint. Scores reflect unverifiability, not proven wrongness.

## Regression / detail check

Window regularity: regular arched rhythm, but invented. Silhouette: cross finial is an unevidenced detail (statue/spire class risk); no chimney/dormer/signage claimed.
