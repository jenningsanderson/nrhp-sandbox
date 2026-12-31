---
nrhp_ref: '78000253'
name: Glimmerstone
state: vermont
county: Windsor
city: Cavendish
address: VT 131
gers_id: f02c5501-5deb-4fbb-ab28-f25c77e2d2ac
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Steep entrance
  gable with scroll bargeboard, oriel, finial, groin-vault porch, two-story bay and extra dormers now
  present, no regression; still held: fourteen-gable roofscape only approximated, sash render as oversized
  rust-brown slabs and stone walls are flat taupe, chimneys oversized.'
lon: -72.6128407
lat: 43.3829664
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000253
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Steep entrance
    gable with scroll bargeboard, oriel, finial, groin-vault porch, two-story bay and extra dormers now
    present, no regression; still held: fourteen-gable roofscape only approximated, sash render as oversized
    rust-brown slabs and stone walls are flat taupe, chimneys oversized.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 2.5
  - 2.5
footprint_problem: fourteen gables simplified to cross-gable massing + dormer, flagged
sculpt: sculpt.py
anchor:
  lon: -72.6128407
  lat: 43.3829664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e4b4f171372752c0202e94a707b14540307a13e8382752c097a6adb607b145406015b9f1382752c09822afbd05b145406b0256583a2752c07adbf1cb05b145400cfa1c693a2752c088951b5602b14540d7be805e382752c0ffdf224102b1454013640454382752c0c808a87004b14540f0ece181372752c0f88c446804b14540e4b4f171372752c0202e94a707b14540
  bbox:
  - -72.6129401
  - 43.3828813
  - -72.6127591
  - 43.3830479
publishable: false
---

# 78000253 — Glimmerstone

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.4/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Glimmerstone: 1.5-story post-and-beam faced snecked ashlar gneiss/mica schist, fourteen roof gables imitation slate (Section 7).
- L-shaped main facade southwest, projecting entrance porch groin vault, chamfered posts, gabled bay oriel window, scroll bargeboards, pineapple finial.
- Two-story bay window balancing entry, steep gabled dormer Gothic windows, three paneled brick ridge chimneys. Photos viewed.

## Match decision

confident-ish (nearest 4.4m, score 35.6). Chosen f02c5501-5deb-4fbb-ab28-f25c77e2d2ac score 35.6, dist 4.4m,
area 184.5m2, Overture height 7.7, name None,
evidence ['dist 4.4m']. Anchor = footprint ring vertex-mean
(-72.6128407, 43.3829664), never the NRHP point [-72.61299380799994, 43.382905685000026].
Footprint problem: fourteen gables simplified to cross-gable massing + dormer, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/ridge 8.0m; Overture height 7.7m.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Signature entrance composition built: steep projecting entrance gable with stepped scroll-bargeboard trim, oriel window and pineapple finial over a groin-vault (arched) porch on chamfered square posts; two-story bay window balancing the entry on the second block; additional steep gabled dormers so the fourteen-gable roofscape reads instead of two plain cross-gables.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
