---
nrhp_ref: '96000385'
name: Buckman, Twing, House
state: vermont
county: Windsor
city: Windsor
address: US 5, approximately .25 mi. N of Chase Island
gers_id: 3ec73bfd-7ad0-4acf-a8d1-c1dcdf34e321
status: held
held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Clapboard wing
  re-materialled/lowered, twin shed porches, Greco-Gothic gable window/vergeboards/finial, stone trim
  and shed garage added, no regression; still held: cream rear wing still towers over the 1.5-story brick
  main, garage door is striped, merged footprint.'
lon: -72.39035474482759
lat: 43.47077046206897
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000385
quality:
  verdict: HELD
  score: 2.5
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.5, verdict HELD); ships with quality noted; Clapboard wing
    re-materialled/lowered, twin shed porches, Greco-Gothic gable window/vergeboards/finial, stone trim
    and shed garage added, no regression; still held: cream rear wing still towers over the 1.5-story
    brick main, garage door is striped, merged footprint.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 2.5
  - 2
footprint_problem: footprint merges main+wing+garage; sub-blocks modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.39035474482759
  lat: 43.47077046206897
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001e000000a99b3006fb1852c0af939ff941bc454008a1cdbbfb1852c097adf54542bc4540f607ca6dfb1852c04f571c7343bc454032db5f87fb1852c0601e32e543bc45401931fd5cfe1852c0efec86c844bc45401931fd5cfe1852c0189a46ee44bc4540606a95aafe1852c0c53fc7a244bc45403c6304f9fe1852c0a8740bb842bc4540017f9d40fd1852c06d00362042bc4540fc4b9c26fd1852c0435376fa41bc4540fc4b9c26fd1852c09d9e776341bc4540017f9d40fd1852c0209738f240bc4540c078060dfd1852c0f7e978cc40bc45402cc203b9fa1852c0681b24e93fbc4540215c0185fa1852c092c8e30e40bc454044bfb67efa1852c092f6f53240bc4540afffdf7dfa1852c0e5f4503640bc4540f7ae415ffa1852c0c160edde40bc454003d0285dfa1852c07a9a82eb40bc454074fe3740fa1852c0f0cae48a41bc45408c40063cfa1852c00e40b4a041bc454027eec220fa1852c02035dc3642bc4540df104f1bfa1852c00e260f5542bc4540035dfb02fa1852c0a8a21ddc42bc45401bb6d210fa1852c019445a1943bc45403f30911cfa1852c025aa5c4d43bc4540f1924957fa1852c0c6a1235e43bc454092cf2b9efa1852c04f571c7343bc45409d352ed2fa1852c0d8405f1f42bc4540a99b3006fb1852c0af939ff941bc4540
  bbox:
  - -72.3905623
  - 43.4707004
  - -72.3902595
  - 43.4708536
publishable: false
---

# 96000385 — Buckman, Twing, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.1/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story 3x4-bay brick-veneered stone-trimmed main block slate gable, Greco-Gothic influence, perpendicular highway (Section 7).
- 2.5-story 4x2-bay clapboard rear east wing asphalt gable one story below main, one-story shed garage north.
- Twin three-bay shed porches square columns eaves facades, no front porch. Photos viewed.

## Match decision

confident-ish (nearest 3.2m, score 36.8). Chosen 3ec73bfd-7ad0-4acf-a8d1-c1dcdf34e321 score 36.8, dist 3.2m,
area 215.7m2, Overture height 7.7, name None,
evidence ['dist 3.2m']. Anchor = footprint ring vertex-mean
(-72.39035474482759, 43.47077046206897), never the NRHP point [-72.39022399699996, 43.47077711900005].
Footprint problem: footprint merges main+wing+garage; sub-blocks modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 4.6m/ridge 7.6m, wing ridge 9.6m; Overture height 7.7m.
4. Judge gate (stage 3, HELD mean 2.1/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Clapboard rear wing re-materialled in trim and lowered below the brick-veneer main block (roof and upper sash re-specified), twin three-bay shed porches built on both eaves facades with square columns and rails, Greco-Gothic pointed gable window with vergeboard brackets and finial, stone trim lintels/sills and foundation, shed garage added; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
