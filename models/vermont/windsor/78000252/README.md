---
nrhp_ref: '78000252'
name: Gay, Daniel, House
state: vermont
county: Windsor
city: Gaysville
address: VT 107
gers_id: 6a5f9350-c3b6-498e-902b-d41e85d2d2bd
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-tier porch
  balustrade, pilastered doorway and Doric portico now read and no regression vs stage 3; still held:
  merged footprint still yields one oversized long block swallowing the 2.5-story house/addition partition,
  roof has a notched gable artifact, porch remains thin/small against the photo.'
lon: -72.69768035
lat: 43.78826129
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000252.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000252.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000252
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Two-tier porch
    balustrade, pilastered doorway and Doric portico now read and no regression vs stage 3; still held:
    merged footprint still yields one oversized long block swallowing the 2.5-story house/addition partition,
    roof has a notched gable artifact, porch remains thin/small against the photo.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: footprint merges main+addition+porch; sub-blocks modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.69768035
  lat: 43.78826129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f0000005232946ea62c52c0d80a3fdde5e44540d56f7033a62c52c096157948e7e44540b711aa2fa62c52c0484a1f5fe7e4454004392861a62c52c054820f6fe7e445408dee2076a62c52c0fb7ec575e7e44540a5ba25dea62c52c03c6e5397e7e4454045c9f500a72c52c0cb283ba2e7e44540109c8e5ba72c52c0245a97bfe7e445402d0ec237a82c52c08ff6e406e8e4454050e4a48ba82c52c0a886a2e5e5e44540d307dc04a92c52c013f5dd08e6e44540804e9c37a92c52c08a6df717e6e4454020466348a92c52c0492245aee5e44540fde2ad4ea92c52c061360186e5e44540af175465a92c52c0b57c13f9e4e445408093b76da92c52c0ead78cc2e4e445407489d981a92c52c020d7e143e4e44540bb664d87a92c52c0b568a620e4e445402f90fbb1a42c52c074ad6296e2e44540db638e8aa42c52c0b5b05d90e3e44540a0a70183a42c52c0d9582ec0e3e44540f3604150a42c52c085f87601e5e4454082042049a42c52c0c0e2152de5e445407023658ba42c52c049980e42e5e445405e42aacda42c52c0670dde57e5e4454011a56208a52c52c03184526ae5e44540763cc159a52c52c037b75384e5e44540b1266085a52c52c019709692e5e44540c3d66ce5a52c52c00861c9b0e5e445401c08c902a62c52c0025cdabae5e445405232946ea62c52c0d80a3fdde5e44540
  bbox:
  - -72.6978472
  - 43.7881649
  - -72.6975272
  - 43.7883309
publishable: false
---

# 78000252 — Gay, Daniel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.7/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story post-and-beam house rectangular plan, white clapboard (Section 7).
- Greek Revival pilastered doorway within porch, wood side panels; two-story three-bay clapboard addition with one-story Doric portico + Queen Anne balustrade.
- Photos viewed; bays from footprint/photos.

## Match decision

confident (point-in-footprint, score 90). Chosen 6a5f9350-c3b6-498e-902b-d41e85d2d2bd score 90.0, dist 0.0m,
area 265.6m2, Overture height 6.9, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.69768035, 43.78826129), never the NRHP point [-72.69771850999996, 43.78819158400006].
Footprint problem: footprint merges main+addition+porch; sub-blocks modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.8m; Overture height 6.9m under-read.
4. Judge gate (stage 3, HELD mean 2.7/5): largest discrepancy in `JUDGE.md`.
5. Fix round: House/addition partition restored inside the merged footprint (trim partition at u=3.5, house cross-reading separated from the east volume), two-tier porch given Queen Anne balustrade rails on both tiers, Greek Revival pilastered doorway with entablature and wood side panels, and the two-story addition given its one-story Doric portico (columns, entablature, pediment, rail) on the front facade.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
