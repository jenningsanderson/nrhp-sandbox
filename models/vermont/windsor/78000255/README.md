---
nrhp_ref: '78000255'
name: McKenstry Manor
state: vermont
county: Windsor
city: Bethel
address: N of Bethel on VT 12
gers_id: 4fc8e64b-1fce-4221-80d1-3dcaf3a340ac
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Georgian pilastered
  doorway/fanlight/sidelights/broken pediment, true three-part Palladian window, foundation, larger chimneys,
  shutters and 1783 ell now read, no regression; still held: ell is a blank beige volume, sash are oversized
  dark slabs, footprint remains assumptive with ell outside it.'
lon: -72.65098895
lat: 43.86473865
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000255
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Georgian pilastered
    doorway/fanlight/sidelights/broken pediment, true three-part Palladian window, foundation, larger
    chimneys, shutters and 1783 ell now read, no regression; still held: ell is a blank beige volume,
    sash are oversized dark slabs, footprint remains assumptive with ell outside it.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: assumptive (score 30, dist 256m polygon offset); ell excluded, flagged
sculpt: sculpt.py
anchor:
  lon: -72.65098895
  lat: 43.86473865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000373a4261ab2952c0b9f880e5adee4540694018d3a72952c0656ab702afee45402d0ec237a82952c0811bcea1b1ee4540e4c51dcaab2952c0052e347cb0ee4540373a4261ab2952c0b9f880e5adee4540
  bbox:
  - -72.6511102
  - 43.8646819
  - -72.6508682
  - 43.8647959
publishable: false
---

# 78000255 — McKenstry Manor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.9/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- Two-story post-and-beam manor, hip roof, low fieldstone foundation, main rectangle five bays wide/three deep (Section 7).
- Asbestos shingles over clapboard; central Georgian doorway semicircular headlight, broken pediment, pilasters, 4/4 sidelights; Palladian window above.
- 1783 original house is present 1.5-story ell/woodshed, not separable in footprint. Photos viewed.

## Match decision

weak polygon-assumptive: sole candidate inside NRHP polygon (162m2, 17.9x9m rect matching 5x3-bay manor). Chosen 4fc8e64b-1fce-4221-80d1-3dcaf3a340ac score 30.0, dist 256.7m,
area 162.0m2, Overture height 5.8, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.65098895, 43.86473865), never the NRHP point [-72.65246541526434, 43.8668525827658].
Footprint problem: assumptive (score 30, dist 256m polygon offset); ell excluded, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/hip 9.2m; Overture height 5.8m under-read.
4. Judge gate (stage 3, HELD mean 2.9/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Bare box given its Georgian identity: pilastered central doorway with fanlight, sidelights and broken pediment, true three-part Palladian window above (arched centre, flanking sash, pilaster strips), low fieldstone foundation band, larger dark chimneys, shutters on the front sash, and the 1783 1.5-story ell/woodshed built at the rear side.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
