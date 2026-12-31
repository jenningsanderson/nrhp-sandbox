---
nrhp_ref: '89000027'
name: Sumner, David, House
state: vermont
county: Windsor
city: Hartland
address: US 5
gers_id: 8bcbf456-4d5d-4ddd-a672-4c9bbcd8fd96
status: held
held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Porte-cochere at
  scale, fanlight/Palladian entrance, roof balustrade, three exterior stacks and east wing added, no regression;
  still held: Federal house remains elongated and fused with ell, entrance detail hidden under porte-cochere,
  balustrade barely legible.'
lon: -72.39866071904763
lat: 43.54045511428571
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000027
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Porte-cochere
    at scale, fanlight/Palladian entrance, roof balustrade, three exterior stacks and east wing added,
    no regression; still held: Federal house remains elongated and fused with ell, entrance detail hidden
    under porte-cochere, balustrade barely legible.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3
  - 3.5
  - 2
footprint_problem: assumptive match (score 29.8); merged footprint sub-blocks, flagged
sculpt: sculpt.py
anchor:
  lon: -72.39866071904763
  lat: 43.54045511428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000002000000160000000b60cac0811952c06146c2082bc5454094e7b0b1811952c06146c2082bc54540ff27dab0811952c01dcfc2f92fc5454035c86eb0811952c06f230ad231c54540e1e01cbf811952c06f230ad231c54540b610e4a0841952c004e3e0d231c54540b610e4a0841952c0cf2b43c131c5454081704fa1841952c011c5e40d30c54540b00bf5aa841952c011c5e40d30c54540e075ec56851952c011c5e40d30c54540e075ec56851952c070cd1dfd2fc54540aad55757851952c07daf21382ec54540aad55757851952c0f4f928232ec545407b6b60ab841952c0f4f928232ec545404bd0baa1841952c0f4f928232ec54540aaeffca2841952c02191b6f127c545401633c2db831952c08cd1dff027c54540e0922ddc831952c0fee8e5c127c54540ffdf2241821952c02d6d82b927c545401d27e032821952c0365f80d82dc54540b1e6b633821952c0f60599092bc545400b60cac0811952c06146c2082bc5454006000000409b66cb831952c0dccbc7ff2ec54540b1f787d2831952c0c69569ea2bc545401c38b1d1831952c0ee08a7052fc545401d27e032821952c05949d0042fc545401d27e032821952c0a10f3bf82ec54540409b66cb831952c0dccbc7ff2ec54540
  bbox:
  - -72.3987635
  - 43.5402748
  - -72.3985406
  - 43.540583
publishable: false
---

# 89000027 — Sumner, David, House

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

- Two-story brick hip-roof Federal residence, fanlight entrance, Palladian window, fieldstone/granite foundation, asphalt hip once slate (Section 7).
- Three exterior brick chimney stacks secondary facades; fanlight curved muntins rosettes, sidelights, paneled pilasters.
- 1.5-story 5x2-bay brick rear ell Neo-Greek Revival c.1972, porte-cochere Doric, one-story brick hip wing east. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 10.2m, 483m2 merged main+ell+wing. Chosen 8bcbf456-4d5d-4ddd-a672-4c9bbcd8fd96 score 29.8, dist 10.2m,
area 483.9m2, Overture height 8.6, name None,
evidence ['dist 10.2m']. Anchor = footprint ring vertex-mean
(-72.39866071904763, 43.54045511428571), never the NRHP point [-72.39849332899996, 43.54020474300006].
Footprint problem: assumptive match (score 29.8); merged footprint sub-blocks, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip 10.2m; Overture height 8.6m.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Main block partitioned from its ell (partition strips, ell roof distinction), porte-cochere rebuilt at scale with four Doric columns and entablature, fanlight/sidelight/pilaster entrance with completed Palladian window above, roof balustrade around the hip eave, three exterior brick chimney stacks against the secondary facades replacing the misplaced pair, one-story east hip wing added; window accent darkened.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
