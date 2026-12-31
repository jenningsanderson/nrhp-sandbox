---
nrhp_ref: '100008015'
name: Stone House, The
state: wyoming
county: Sheridan
city: Wyarno
address: 142 SR Buffalo Creek Rd.
gers_id: 02e4e787-ec70-47b4-96e5-3096d6f7b6aa
status: held
lon: -106.69063163333334
lat: 44.79152258333334
eave_height_m: 6.1
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008015
  substitute: https://sheridanclt.org/projects/the-stone-house/
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality
    noted, iteration continues; provisional typological form: nomination not digitized,
    no house photo; orientation/fenestration inferred'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.69063163333334
  lat: 44.79152258333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000a3a025d934ac5ac0ede98fd552654640afaa03c534ac5ac04913ef004f6546401bda5b2533ac5ac07eca8c124f65464004988d2933ac5ac019a3bfe14f65464034958fee31ac5ac0d1dc54ee4f65464040cd7ffe31ac5ac0471becf252654640a3a025d934ac5ac0ede98fd552654640
  bbox:
  - -106.6907256
  - 44.7914735
  - -106.6905476
  - 44.7915939
publishable: false
held_reason: 'below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues; provisional typological form: nomination not digitized, no
  house photo; orientation/fenestration inferred'
gers_ids:
- 02e4e787-ec70-47b4-96e5-3096d6f7b6aa
- 76981bd0-5c43-4994-a0b8-a68ab0034642
---

# 100008015 - Stone House, The

Bespoke `sculpt.py` (no arguments; `--stage 1|2|3` reproduces rounds in
`rounds/`, stage 3 = candidate, hash-verified). `render.png` rendered;
no nomination photo exists to compare (see Evidence). No generator/textures.

## Evidence
**NPS Text/Photos not digitized** (placeholder returned 2026-12-30).
Substitute labelled evidence: Sheridan Community Land Trust Stone House
page — 1898 native-stone Foursquare Classical Revival, symmetrical facade,
hipped roof with dormers, center-hall plan; contributing 1922 Lunch House,
small wood-frame gable-roof one-room building. No house photo obtained;
fenestration, porch, and facade orientation (modelled south) are
typological/provisional and flagged for judge.

## Match decision / footprintProblem
Top candidate 3696f0d3 (21.3x13.3 m rotated ML rectangle SW) rejected as
too large/long for a Foursquare house; left as unmodelled agricultural
building. **Reassignment flagged:** house = 02e4e787 v4, 14.1x13.3 m
near-square, Overture height 6.07 m. Lunch House modelled as second
footprint 76981bd0 v4 (7.8x7.6 m SE), consistent with 2 contributing
buildings. footprintProblem: SE notch in house footprint (porch/ell)
provisional; orientation unverified.

## Stages, palette, heights
Stage 1 stone block + hip roof + Lunch House; stage 2 symmetrical
windows, dormers, chimneys, Lunch House openings; stage 3 belt course,
cornice, front porch, quoins. Native-stone walls, dark roof, white trim.
Eave 6.1 m, ridge 9.3 m, chimneys 9.6 m.

## Gaps
No photo evidence; porch/dormer placement and window rhythm typological;
large SW agricultural footprint unmodelled (identity not contributing);
root-cellar/speakeasy interior not modelled.

## Stage 5 fix round (HELD, PENDING-REJUDGE)
Stage-3 judge: HELD, mean 2.20 (2.5/2.0/2.0/2.5/2.0),
footprintProblem: unsure-match. No better evidence found 2026-12-30:
SCLT pages confirm 1898 native-stone Foursquare Classical Revival,
symmetrical facade, hipped roof with dormers, center-hall plan, 1922
wood-frame gable Lunch House (contributing, not in easement), original
fireplaces; still no house photograph or nomination form located, and
Mapillary has no panoramas within 500 m. Fixes therefore simplify
unevidenced detail: front porch, quoins, belt course and east dormer
removed; one centred south dormer kept as a proper dormer block
(dormers documented, count/placement provisional); Lunch House
recoloured from near-black navy to pale wood-frame (colour still
provisional) with openings reduced to door + one window; foundation
slab replaced by band; stone chimneys kept (fireplaces documented).
Regression/detail check: symmetrical regular fenestration retained,
single dormer, no porch/quoins or other invented Classical Revival
trim. Unresolved: house/Lunch House GERS identity, facade orientation
(modelled south), SE notch (porch/ell asserted, unmodelled as such),
fenestration rhythm — all provisional pending nomination/SHPO photos
and address/parcel/imagery convergence in latest Overture.
`sculpt.py` clean standalone no-arg stage 5; `candidate.gltf` =
`rounds/stage-5.gltf` hash-identical (fresh run verified); render.png
re-rendered (no photo viewpoint exists).

## Judge reviews

# 100008015 — Stone House, The — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: reassigned
footprintProblem: unsure-match

## Evidence summary
NPS Text/Photos are not digitized (placeholder PDFs in cache). Substitute Sheridan Community Land Trust text only: 1898 native-stone Foursquare Classical Revival, symmetrical facade, hipped roof with dormers, center-hall plan, contributing 1922 wood-frame Lunch House. No house photograph was obtained; the cached substitute image is a trolley on a trestle, not the house, and provides no form evidence. Candidate verified byte-identical to rounds/stage-3.gltf (md5 1742577c26a430c7691ae8fefe2181d5).

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.0 |
| Features | 2.0 |
| Materials | 2.5 |
| Footprint | 2.0 |
| Mean | 2.20 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.20 vs required >=3.5; categories below 3: Massing, Openings, Features, Materials, Footprint; footprint 2.0 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
The form is typological invention on a reassigned footprint: top candidate was rejected on size and house GERS 02e4e787 (14.1x13.3 m) plus Lunch House 76981bd0 were selected from a local extract with no photo, address, or orientation convergence shown. Porch, dormer placement, fenestration rhythm, chimneys and south facade orientation are unverified, so component plausibility cannot establish identity.

## Other discrepancies
- Front porch with thin posts and the two small hipped dormers are generic Foursquare devices, not evidence-based features; dormers read as triangular holes in the roof.
- Lunch House renders near-black navy, contradicting a small wood-frame building with no documented dark colour; its gable/openings are invented.
- SE notch in the house footprint is asserted as porch/ell without evidence; quoins/belt course are generic Classical Revival trim.

## Fixes
- Obtain nomination or dated photographs (SHPO/land-trust archive) and verify house/Lunch House identity, orientation, porch and dormers before any pass.
- Confirm both GERS assignments against address/parcel/imagery in latest Overture; if convergence cannot be shown, keep unsure-match and record alternatives.
- Remove or explicitly provisionalise invented porch/dormer/quoins and recolour the Lunch House from evidence.
## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (sha256 6a22698b07cf…). No house photograph or digitized nomination exists in the cached evidence; judged against the labelled Sheridan Community Land Trust substitute text summarised in README. No new NPS fetch needed.

Identity: reassigned/provisional
footprintProblem: unsure-match

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.60 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.60 vs required >=3.5; Openings, Features and Footprint are below 3, and footprint fit 2.0 is below the required >=3. A typological form on an unsure-match reassigned footprint cannot be passed on component plausibility.

## Largest remaining discrepancy

Identity and form remain unverified: the top candidate was rejected on size and house GERS 02e4e787 (14.1x13.3 m) plus Lunch House 76981bd0 were reassigned from a local extract with no photograph, address/parcel, or orientation convergence shown. Facade orientation (modelled south), fenestration rhythm, dormer count/placement, chimneys and the SE footprint notch (asserted porch/ell, but the sculpted walls are a plain rectangle that does not express the notch) are all provisional.

Improved vs stage 3, per fix: invented front porch, quoins, belt course and east dormer removed (improved — less unevidenced Classical Revival trim); the single centred south dormer is now a proper dormer block rather than a triangular roof hole, and dormers are at least documented in the substitute text (improved, placement still provisional); Lunch House recoloured from near-black navy to pale wood-frame with openings reduced to door plus one window (improved, colour still provisional); foundation slab replaced by a band (improved). Mean 2.20 -> 2.60.

Regressed: nothing material regressed; the remaining weakness is absence of evidence, not new invention. Stone walls render as flat uniform tan with little native-stone character, and the symmetrical dark windows remain generic.

Regression/detail check: fenestration is regular and symmetrical as the substitute text describes, with a single dormer and no porch/quoins or other invented trim; silhouette is a plain two-storey hip-roofed near-square block plus small gabled Lunch House, with no over-complication. That restraint is honest, but it also means Openings/Features cannot score above provisional.

Next fixes: (1) obtain the nomination form or dated photographs (SHPO / land-trust archive) and verify house and Lunch House identity, orientation, porch, dormers and fenestration before any pass; (2) confirm both GERS assignments against address/parcel/imagery in the latest Overture, recording alternatives if convergence cannot be shown; (3) express or explain the SE notch in the massing once evidence exists.
