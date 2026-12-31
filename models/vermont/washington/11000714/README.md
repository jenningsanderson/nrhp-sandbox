---
nrhp_ref: '11000714'
name: Beck and Beck Granite Shed
state: vermont
county: Washington
city: Barre
address: 30 Granite St.
gers_id: cbe7e036-6206-4e0d-ac50-0fe82d77371a
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Continuous clerestory
  glazed band, 13-bay pilaster rhythm, legible north office and lean-to addition now read. Shed additions
  still rival the main 30x175ft shed in mass and partition inside the merged footprint is inferred from
  documented dimensions.
lon: -72.50601906086956
lat: 44.19920155217391
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000714.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000714.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000714
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Continuous clerestory
    glazed band, 13-bay pilaster rhythm, legible north office and lean-to addition now read. Shed additions
    still rival the main 30x175ft shed in mass and partition inside the merged footprint is inferred from
    documented dimensions.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: merged footprint includes additions/store; main shed partition inferred from documented
  30x175ft, flagged
sculpt: sculpt.py
anchor:
  lon: -72.50601906086956
  lat: 44.19920155217391
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000c03e3a75652052c0d9565815861946404e0af31e672052c0698d4127841946402b20a3f2652052c0cf166b1382194640a83eeb75662052c0ffe2be7a81194640b509e69e642052c01903eb387e1946407f219a2f652052c0d25625917d194640ddc13ef0672052c0ede75e7182194640beea121f692052c05357e31181194640dfeaef5b632052c04c2fd6dc761946401c9947fe602052c0eb90f69a79194640179d2cb55e2052c0e855f88e751946404e74a7855c2052c0e6913f1878194640ed3488c55e2052c0de944d147c194640ace639225f2052c0d242b8b87c1946406ac999dc5e2052c037da160a7d194640a0ae49125f2052c055ab0a687d19464065822bea5d2052c0b37ff9bf7e194640ac730cc85e2052c0cabb8f48801946404089cf9d602052c0e34b4d277e1946401a8dd717642052c0e6385c5084194640037f53b3622052c01beac1ee851946405cad1397632052c0c1e03f8287194640313f3734652052c033d06ba285194640c03e3a75652052c0d956581586194640
  bbox:
  - -72.5064161
  - 44.1989001
  - -72.5056471
  - 44.1994479
publishable: false
---

# 11000714 — Beck and Beck Granite Shed

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1933 straight granite shed, tall single story 30x175ft, 13 bays, gable roof, long side walls, intact clerestory window band on side walls, shed additions along long sides (Section 7).
- Gabled office attached at north elevation facing Granite Street; earlier retail store connected west; vinyl siding obscures details.
- Modelled main 13-bay shed with clerestory band, south shed addition and north office block inside merged footprint. Photos PDF placeholder; text only.

## Match decision

reassigned-assumptive: nearest footprint cbe7e036 at 7.5m (named ReSOURCE, current occupant), 1475m2 merged shed complex; no closer candidate. Chosen cbe7e036-6206-4e0d-ac50-0fe82d77371a score 32.5, dist 7.5m,
area 1474.5m2, Overture height 7.0, name 'ReSOURCE',
evidence ['dist 7.5m']. Anchor = footprint ring vertex-mean
(-72.50601906086956, 44.19920155217391), never the NRHP point [-72.50594359599995, 44.19931139000005].
Footprint problem: merged footprint includes additions/store; main shed partition inferred from documented 30x175ft, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 10.2m tall single story; Overture height 7.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.5 (massing/roof 2.5, openings/bays 2.5, features 2.5, materials/color 2.5, footprint fit 2.5). Largest discrepancy: Intact clerestory window band is not legible (tiny sparse slots), 13-bay rhythm is weak, north gabled office is a small appendage, and shed additions/store become huge flat-roofed masses rivalling the main shed. Partition inside merged footprint is inferred from documented 30x175ft. Photos placeholder, judged on Section 7.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Made the intact clerestory a continuous glazed band on both long walls, marked the 13-bay rhythm with pilasters, gave the north gabled office a legible door, windows, gable arch and sign band, and rebuilt the huge flat-roofed shed addition as a lean-to sloping to the main shed; doors and windows enlarged with dark glass. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
