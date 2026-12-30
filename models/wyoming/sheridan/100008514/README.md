---
nrhp_ref: '100008514'
name: George, Stephen, Homestead
state: wyoming
county: Sheridan
city: Sheridan
address: 86 Peno Rd.
gers_id: ce643583-0aaa-4772-9f34-08fd1a39e9e1
status: held
lon: -106.89722928
lat: 44.7749405
eave_height_m: 6.5
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008514.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008514.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008514
  substitute: https://sheridanclt.org/projects/stephen-george-homestead/
  nomination_form_sclt: https://sheridanclt.org/wp-content/uploads/2025/02/86PenoRd_NPS-Form-10-900-NRHP-RegistrationForm_sg.pdf
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; provisional size/position identity within complex; completeness
    correct (2 contributing buildings per nomination form), house blocks exceed documented
    size, orientation provisional
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.89722928
  lat: 44.7749405
  method: footprint-ring-vertex-mean (sculpt origin, house footprint)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 0103000000010000000b000000d69c723b6ab95ac04cd75dea31634640dbb86a436ab95ac051604bd9336346406393a1cf6cb95ac05d6a29c53363464028d714c86cb95ac063192ce6316346409270c6d56db95ac0feddf1dc3163464003b6deca6db95ac05f7cd11e2f634640e6e786a66cb95ac0c4b70b282f6346404507c9a76cb95ac0facacd812f634640abbb687e6bb95ac0f4c5de8b2f63464010f7a2876bb95ac052dc4ce031634640d69c723b6ab95ac04cd75dea31634640
  bbox:
  - -106.8973288
  - 44.7748755
  - -106.8971089
  - 44.7750198
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; provisional size/position identity within complex; completeness
  correct (2 contributing buildings per nomination form), house blocks exceed documented
  size, orientation provisional
gers_ids:
- ce643583-0aaa-4772-9f34-08fd1a39e9e1
- cec98d0f-bcc9-4162-98b3-6d0208a3a258
---

# 100008514 - George, Stephen, Homestead

Bespoke `sculpt.py` (no arguments; `--stage 1|2|3` reproduces rounds in
`rounds/`, stage 3 = candidate, hash-verified). `render.png` rendered and
compared with substitute barn photo. No generator/photo textures.

## Evidence
**NPS Text/Photos not digitized** (placeholder returned 2026-12-30).
Substitute labelled evidence: Sheridan Community Land Trust — 1881 log
cabin, early-1900s Late Victorian brick house (bricks baked on site),
limestone English barn; substitute barn-front photo viewed (stone gable
front, diamond vent, hay door, split stable door with green Z-brace,
small square windows, metal roof), cached locally only, not committed.
Complex: 4 contributing buildings.

## Match decision / footprintProblem
Principal brick house = ce643583 v3 (17.4x16.0 m stepped plan, Overture
height 6.49 m); stone barn = cec98d0f v3 (17.5x11.4 m NW), both in
FOOTPRINTS. Top candidate e5cacd4a (38.6x10.7 m merged long footprint S)
**not modelled**: cabin+sheds identity not defensibly separable — flagged
unmodelled complex member. footprintProblem: barn Overture height 3.43 m
understates tall stone barn; house roof/porch typological (no house photo).

## Stages, palette, heights
Stage 1 house blocks + barn massing; stage 2 house windows/dormer/
chimneys, barn gable-front openings per photo; stage 3 cornice,
foundation, south porch, barn base/ridge. Red brick house, limestone barn
(trim stone), grey roofs. House eave 6.5 m ridge 9.2 m; barn ridge 8.6 m.

## Gaps
Log cabin and fourth contributing building unmodelled (merged footprint);
house fenestration/porch unverified; barn diamond vent approximated as disc.

## Stage 5 fix round (HELD, PENDING-REJUDGE)
Stage-3 judge: HELD, mean 2.50 (2.5/2.5/2.5/3.0/2.0),
footprintProblem: one-of-several. NEW EVIDENCE 2026-12-30: the
nomination form itself, hosted by Sheridan Community Land Trust
(cached in NPS cache as 100008514-sclt-nomination.pdf), supersedes the
substitute summary. It records only TWO contributing buildings (stone
barn + brick house) and 1 contributing site; the log cabin, garage and
spring house are NOT contributing resources, so the cabin is correctly
unmodelled and the judge's largest discrepancy premise (2 of 4
contributing buildings missing) does not hold. Section 7: house is
two-story Gothic Revival (not Late Victorian) with L-shaped gable
roof, asphalt shingles, stone foundation, sash windows with original
stone arch lintels, front door stone lintel over transom, front facing
Prairie Dog Creek, late-20th-century west addition on the former
screen-porch/kitchen-door side; barn is 31x34 ft (9.45x10.36 m),
fossiliferous limestone, metal over wood-shingle gable roof, 10
windows / 3 doors, front facing the house, connected wooden addition
(coop/stalls). Fixes: house hip roof replaced by L-shaped gables,
south porch/dormer/chimneys/cornice removed (unevidenced), windows
given stone arch lintels in a regular rhythm, west part modelled as
lower addition; barn shrunk from full 17.2 m footprint to documented
9.45x10.36 m at the footprint's east end with low wooden addition
west, gable front moved to east end facing house with true diamond
vent (was disc), hay door, split stable door with green Z-brace,
tall lower/square upper front windows, small side windows, third
door north (10 windows/3 doors per nomination).
Regression/detail check: regular arch-lintel rhythm, no dormers or
porch canopies, silhouette = L-gable house + steep barn gable only.
Unresolved: no house photograph (nomination photo log lists 14 photos,
not in the form PDF), so house fenestration count/rhythm and front
orientation (modelled south; creek direction unverified) remain
provisional; barn addition extent and house addition split within
their footprints are inferred; GERS identities still rest on
size/position, pending parcel/imagery convergence. Mapillary: no
panoramas within 500 m. `sculpt.py` clean standalone no-arg stage 5;
`candidate.gltf` = `rounds/stage-5.gltf` hash-identical (fresh run
verified); render.png re-rendered SE viewpoint, barn east front and
house south/east vs barn photo.

## Judge reviews

# 100008514 — George, Stephen, Homestead — Stage 3 Judge Review

Independent judge: separate critical judge, not the sculptor. Ship-everything/honest-quality rules apply: held models ship with scores recorded; a hold is not withholding.

Identity: complex-partial
footprintProblem: one-of-several

## Evidence summary
NPS Text/Photos not digitized. Substitute land-trust text: 1881 log cabin, early-1900s Late Victorian brick house, limestone English barn, 4 contributing buildings. One substitute barn-front photo viewed: steep stone gable front, diamond vent, central hay door, split stable door with green Z-brace, small square windows, metal roof. No house or cabin photo. Candidate verified byte-identical to rounds/stage-3.gltf (md5 d59384f4c13a137d999b1a82aa19d2ba).

## Scores
| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 2.0 |
| Mean | 2.50 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 2.50 vs required >=3.5; categories below 3: Massing, Openings, Features, Footprint; footprint 2.0 vs required >=3. Provisional/reassigned/merged identity, inferred form, unmodelled principal resources, or footprint fit <3 cannot be passed on component appearance.

## Largest discrepancy
Two of four contributing buildings — including the 1881 log cabin, a principal resource — are unmodelled because the 38.6x10.7 m southern merged footprint could not be separated. A house+barn subset cannot pass as the homestead complex.

## Other discrepancies
- Brick house massing, roof form, triple-gablet south porch, dormer and fenestration are typological; no house photo supports Late Victorian detailing, and the porch reads as three disconnected canopies.
- Barn is modelled from one gable-front photo but render shows mainly a long side with sparse small windows; diamond vent is approximated as a disc and the green Z-brace stable door is not legible at this scale/orientation.
- House/barn GERS identities rest on size/position in a local extract without nomination plan; barn height was overridden from Overture 3.43 m to 8.6 m ridge on photo proportion alone.

## Fixes
- Get nomination/SHPO plan and photos; separate or explicitly model the cabin and fourth contributing building from the merged southern footprint, or keep complex-partial held.
- Verify house and barn GERS by parcel/imagery convergence and document which footprint is which resource.
- Re-sculpt house roof/porch/fenestration and barn gable-front openings (diamond vent, hay door, Z-brace) from photographs, not typology.
## Re-judge (stage 5)

Independent critical re-judge: I did not sculpt or fix this model. Candidate verified hash-identical to `rounds/stage-5.gltf` (sha256 c7b83095b66a…). Judged against the SCLT-hosted nomination form cached in the NPS cache as `100008514-sclt-nomination.pdf` (text extract `100008514-sclt.txt`, Section 7 and resource count read directly) and the cached substitute barn-front photo; no new NPS fetch needed.

Completeness, assessed honestly: the stage-3 largest-discrepancy premise no longer holds. The nomination form records only TWO contributing buildings (stone barn + brick house) and 1 contributing site; the log cabin, garage and spring house are not contributing resources. Both contributing buildings are modelled, so the cabin is correctly unmodelled and completeness is now correct.

Identity: provisional (one-of-several complex; size/position assignment)
footprintProblem: one-of-several

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| Mean | 3.10 |

Verdict: HELD

Pass-bar assessment: FAIL — mean 3.10 vs required >=3.5, and Footprint 2.5 is below both the no-category-below-3 rule and the footprint-fit >=3 rule, even though completeness is now correct. Unresolved size/position identity for the two modelled resources cannot be passed on component appearance.

## Largest remaining discrepancy

Size/position identity within the complex is still inferred, not converged. The barn is correctly shrunk to the documented 31x34 ft (9.45x10.36 m) but its placement at the east end of the 17.5 m barn footprint, with the wooden addition filling the rest, is inferred; the house fills a 17.4x16.0 m stepped footprint, yet the nomination gives the original house as 1,900 sq ft over two storeys (~88 m2 footprint) plus a 1,000 sq ft addition including basement, while the sculpted original blocks alone cover roughly 138 m2 of footprint — materially larger than the documented house. House front orientation (modelled south; nomination says the front faces Prairie Dog Creek, direction unverified) and the addition split are likewise provisional, and no house photograph was available (the form's 14-photo log is not in the PDF).

Improved vs stage 3, per fix: completeness premise corrected from the nomination form itself (major improvement — see above); house hip roof replaced by the documented L-shaped gables and the unevidenced south porch canopies, dormer, chimneys and cornice removed (improved); house windows given stone arch lintels in a regular rhythm and the west part modelled as the lower late-20th-century addition (improved, rhythm provisional); barn shrunk from the full footprint to documented dimensions with low wooden addition west, gable front moved to the east end facing the house, true diamond vent replacing the disc, hay door, split stable door with legible green Z-brace, and tall lower / square upper front windows matching the barn photo (improved). Mean 2.50 -> 3.10.

Regressed / not fully fixed: the house windows render as fully arched green sashes, which overstates the evidence — the nomination documents sash windows with stone arch lintels, not arched sash — and their count/rhythm is invented; the barn as sculpted has 8 windows (4 front + 4 side), not the documented 10, so the README's 10-window claim is not met in the model; both additions are walled in the dark grey roof material with no evidence for that colour/material.

Regression/detail check: no dormers or porch canopies remain, openings keep a regular rhythm, and the silhouette is only the L-gable house plus steep barn gable — no regression into over-complication and no silhouette-detail error beyond the arched-sash overstatement noted above.

Next fixes: (1) verify house and barn GERS identity and within-footprint placement by parcel/imagery convergence, and reconcile the house footprint area with the documented 1,900 sq ft original + 1,000 sq ft addition (shrink/re-split the blocks if the footprint is merged or oversized); (2) obtain the nomination photographs (photo log items 7-13 for the house) to fix house fenestration count/rhythm, front orientation toward Prairie Dog Creek, and the front-door transom/lintel; (3) make the house sashes rectangular under stone arch lintels, add the barn's two missing windows to reach the documented 10, and give both additions an evidenced material/colour.
