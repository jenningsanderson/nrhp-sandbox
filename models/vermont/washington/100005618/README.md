---
nrhp_ref: '100005618'
name: East Calais General Store
state: vermont
county: Washington
city: Calais
address: VT14, Marshfield Rd., Batten Rd., Back St., and Moscow Woods Rd.
gers_id: 7e062e86-3719-43d0-bff4-f3e7c2978027
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Defining two-story
  gable porch now built in front of the three-bay block with enlarged storefront/entry and cornice returns;
  white clapboard correct. Long ell/garage masses still dominate the composition and porch posts/rails
  are thin; judged on substitute summary.
lon: -72.43025715
lat: 44.3655003
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005618
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Defining two-story
    gable porch now built in front of the three-bay block with enlarged storefront/entry and cornice returns;
    white clapboard correct. Long ell/garage masses still dominate the composition and porch posts/rails
    are thin; judged on substitute summary.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3.5
  - 3
footprint_problem: complex merged footprint (55x22m bounding) includes ells/garage additions; main store
  + ell modelled, garage wing simplified
sculpt: sculpt.py
anchor:
  lon: -72.43025715
  lat: 44.3655003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000dc2ffa658b1b52c076f5cf78c72e4640dc9f8b868c1b52c053dd6d28c62e46405facb9ed8c1b52c07c4276dec62e464082c41b3e8e1b52c08f858d57c52e4640d00e13688b1b52c04442a55bc02e4640367e97088a1b52c0fc7502f5c12e4640547a01518b1b52c09015fc36c42e46400f56ad96851b52c01b423ae1ca2e464062f54718861b52c0aa108fc4cb2e46407bf83251841b52c01a08b8d6cd2e464033463536851b52c0967f8868cf2e464068f79ad4861b52c0deef0687cd2e4640d9f79793861b52c038691a14cd2e46408a969757891b52c0b6c480dbc92e4640baa46abb891b52c0392dd38aca2e4640777ef6c88b1b52c0cfde7426c82e4640dc2ffa658b1b52c076f5cf78c72e4640
  bbox:
  - -72.4305568
  - 44.3652453
  - -72.429951
  - 44.3657046
publishable: false
---

# 100005618 — East Calais General Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement; no
stage-4, judge gate), `stage-5.gltf` (judge-fix round). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-washington` (84 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Stage-5 fix applied — awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 + photos)

- Nomination PDFs placeholders; substitute VT SHPO success-story summary via web search 2026-12-30.
- c.1850 Greek Revival general store (Clarence Dwinnell Store), two-story gable porch with chamfered posts, deep stylized cornice returns, large storefront windows, central entry, three-bay main block; store below, dwelling above.
- Front addition formerly milliner/library with lodge hall above and horse sheds below; east ell. Footprint plan shows main block + long ell + side wing.

## Match decision

confident (point-in-footprint, score 90). Chosen 7e062e86-3719-43d0-bff4-f3e7c2978027 score 90.0, dist 0.0m,
area 616.2m2, Overture height 8.5, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.43025715, 44.3655003), never the NRHP point [-72.43038140799996, 44.36544222200007].
Footprint problem: complex merged footprint (55x22m bounding) includes ells/garage additions; main store + ell modelled, garage wing simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2 stories + porch; Overture height 8.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 judge fix (2026-12-30)

Independent stage-3 judge: HELD, mean 2.4 (massing/roof 2.5, openings/bays 2, features 2, materials/color 2.5, footprint fit 3). Largest discrepancy: Defining two-story gable porch with chamfered posts is absent entirely, large storefront windows and central entry shrink to small dark slots, and main three-bay Greek Revival block is lost among dominant ell/garage masses with warped roofs. Deep cornice returns not legible. Nomination PDFs are placeholders, judged on substitute summary.

Fix applied in `sculpt.py` (stage-5 = `candidate.gltf` = `rounds/stage-5.gltf`): Built the defining two-story gable porch (deck, mid floor, gabled roof, chamfered posts and rails on both levels) in front of the three-bay Greek Revival block, enlarged the storefront windows and central entry under a sign band, added deep cornice returns, and gave the side wing carriage doors so ell/garage masses read as secondary. Rendered and checked against the stage-3 candidate for regression (massing, footprint partition and window rhythm retained except where the fix deliberately changed them). Awaiting independent re-judge; no score claimed by the fixer.
