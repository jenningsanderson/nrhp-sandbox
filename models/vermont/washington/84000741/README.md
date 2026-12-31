---
nrhp_ref: '84000741'
name: Gale-Bancroft House
state: vermont
county: Washington
city: Plainfield
address: Brook Rd.
gers_id: 5d0904c4-a29f-4eb5-b114-b874e39c5b17
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; White clapboard
  east wing restoring brick/clapboard contrast, rear shed dormer and setback junction fix the stage-3
  all-brick discrepancy with no massing regression; still held because windows render as jagged X-slashes,
  kneewall barely reads, wing is oversized vs main cottage, and identity is assumptive.
lon: -72.4230178125
lat: 44.2754061125
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000741
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; White clapboard
    east wing restoring brick/clapboard contrast, rear shed dormer and setback junction fix the stage-3
    all-brick discrepancy with no massing regression; still held because windows render as jagged X-slashes,
    kneewall barely reads, wing is oversized vs main cottage, and identity is assumptive.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 3.0
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: weak score (28.9); plan/distance converge, flagged; wing wall material differs (clapboard)
  not distinguished in palette
sculpt: sculpt.py
anchor:
  lon: -72.4230178125
  lat: 44.2754061125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000e2840b9121b52c074f7efb03f234640e62494be101b52c0922a40ca3e2346409ea6e03a101b52c032022a1c412346402625f37e121b52c0c0fe902342234640c12ed4ab121b52c0a3a3665941234640d206bbbc141b52c0eaab504942234640cba20b45151b52c02d5f97e13f23464026af29eb121b52c0a4671fd03e2346400e2840b9121b52c074f7efb03f234640
  bbox:
  - -72.4231732
  - 44.2753537
  - -72.4228656
  - 44.2754604
publishable: false
---

# 84000741 — Gale-Bancroft House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.6, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Gale-Bancroft House: 1.5-story 5x3-bay compact gabled brick Classic Cottage, low kneewall, brick veneer main block asphalt roof, 1.5-story gabled clapboard wing set back on east gable end, wood shingle wing roof (Section 7).
- Rear two-bay shed-roofed dormer on wing; barn separate, not modelled.
- Footprint L-plan matches main block + east wing.

## Match decision

reassigned-assumptive: nearest footprint 5d0904c4 at 11.1m, L-plan matching house+wing. Chosen 5d0904c4-a29f-4eb5-b114-b874e39c5b17 score 28.9, dist 11.1m,
area 190.5m2, Overture height 7.0, name None,
evidence ['dist 11.1m']. Anchor = footprint ring vertex-mean
(-72.4230178125, 44.2754061125), never the NRHP point [-72.42327946399996, 44.27547615000003].
Footprint problem: weak score (28.9); plan/distance converge, flagged; wing wall material differs (clapboard) not distinguished in palette.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.2m from 1.5 stories; Overture height 7.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

East wing corrected to white clapboard so the documented brick/clapboard contrast reads; rear two-bay shed dormer added on the wing, kneewall band and gable-end setback junction emphasised, 5x3-bay rhythm regularised. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 249546, sha256 a9908ec17206b91ed8eac06ceb409c86f219c50167d8fd72276ab276920cb169.
