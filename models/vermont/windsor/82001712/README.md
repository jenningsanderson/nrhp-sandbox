---
nrhp_ref: '82001712'
name: Lockwood-Boynton House
state: vermont
county: Windsor
city: North Springfield
address: 1 School St.
gers_id: 439a0683-b5ae-4d37-a867-10154f5e3c32
status: held
held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Clapboard enlargement,
  arcaded street facades with stringcourse and wing fanlights/cupola improve identity, no regression;
  still held: square-plan 5x5-bay hip house still reads as a long brick bar with a long wing, arcade is
  flat panels on one street side, shutters absent.'
lon: -72.52603115833334
lat: 43.333191575
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001712.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001712.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001712
quality:
  verdict: HELD
  score: 2.4
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.4, verdict HELD); ships with quality noted; Clapboard enlargement,
    arcaded street facades with stringcourse and wing fanlights/cupola improve identity, no regression;
    still held: square-plan 5x5-bay hip house still reads as a long brick bar with a long wing, arcade
    is flat panels on one street side, shutters absent.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2
footprint_problem: footprint merges house+wing+ell; sub-blocks modelled
sculpt: sculpt.py
anchor:
  lon: -72.52603115833334
  lat: 43.333191575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000091e4034caa2152c0a99f3715a9aa4540aa5a1cdfa82152c032b15472a9aa4540f17cab1aa92152c0373a4261abaa4540e3384b24ac2152c0029d499baaaa45406d36fba8ab2152c08d1c339aa6aa4540253fe257ac2152c0bd72bd6da6aa45403d539e2fac2152c09a5a5b1da5aa4540aec96482ab2152c06a04d149a5aa4540f6c07dd3aa2152c031186d9f9faa4540bcf6bb66a82152c01389f83da0aa4540bb97fbe4a82152c07cff3053a4aa4540f750ecb2a92152c0dcd9571ea4aa454091e4034caa2152c0a99f3715a9aa4540
  bbox:
  - -72.526144
  - 43.3329963
  - -72.5259034
  - 43.3333551
publishable: false
---

# 82001712 — Lockwood-Boynton House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.2/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Federal two-story five-by-five-bay hip-roof square-plan house c.1813 enlargement of c.1800 brick tavern (Section 7).
- Brick street facades arcaded first stories symmetrical central entrances, keystoned arches on piers, stone stringcourse; west/north clapboard enlargement.
- 1950s one-story north wing + east ell garage, slate gable, semicircular fanlights, hip cupola. Photos viewed.

## Match decision

confident (named, point-in-footprint, score 115). Chosen 439a0683-b5ae-4d37-a867-10154f5e3c32 score 115.0, dist 0.0m,
area 427.1m2, Overture height 8.2, name 'Lockwood-Boynton House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Lockwood-Boynton House'"]. Anchor = footprint ring vertex-mean
(-72.52603115833334, 43.333191575), never the NRHP point [-72.52607074199994, 43.33315679700007].
Footprint problem: footprint merges house+wing+ell; sub-blocks modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip 10.4m; Overture height 8.2m.
4. Judge gate (stage 3, HELD mean 2.2/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Square-plan 5x5-bay hip house partitioned from the merged bar (west 15.2 m square with its own hip roof), east/north enlargement re-materialled in light clapboard (trim) with sash reinstated, arcaded first stories built on both street facades (keystoned arches on piers, central entrances, stone stringcourse), and the long wing partitioned, given semicircular fanlights and its hip cupola retained.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
