---
nrhp_ref: '79002613'
name: Keefe Row
state: wyoming
county: Laramie
city: Cheyenne
address: E. 22nd St. and Evans Ave
gers_id: 07759b04-fcc5-45bc-849e-7064121e90fa
gers_ids:
- 07759b04-fcc5-45bc-849e-7064121e90fa
- fcc4dca5-d0df-4f17-8d1c-370ace6d5d6f
- 13b9a2f6-cec3-4402-873a-b16fc5e35894
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: 'PARTIAL: three large candidates 07759b04-fcc5-45bc-849e-7064121e90fa
  v3, fcc4dca5-d0df-4f17-8d1c-370ace6d5d6f v3, 13b9a2f6-cec3-4402-873a-b16fc5e35894
  v3, each 91.1 m2, polygon-overlap 1.00, approx 12.4x7.5 m in a row along Evans Ave,
  modelled as three cottages without assigning street addresses; other six of nine
  cottages NOT modelled; two small 38.6 m2 candidates treated as likely outbuildings,
  not modelled'
lon: -104.8138606
lat: 41.1395201
eave_height_m: 5.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002613
sculpt: sculpt.py
anchor:
  lon: -104.8138606
  lat: 41.1395201
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 01030000000100000005000000360eab2e16345ac0214a6a57d7914440cc04680014345ac044bef0efd8914440a2540ca114345ac09c4539e2da914440d7bdbacf16345ac079d1b249d9914440360eab2e16345ac0214a6a57d7914440
  bbox:
  - -104.8139994
  - 41.1393842
  - -104.8137208
  - 41.1396551
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002613 - Keefe Row

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Nine 1890s red-brick cottages in L configuration plus mirror house: each rectangular, twice as long as wide, 1.5 stories, steep gable ridge over 30 ft, small frame porches, chimneys, frame dormers and full-height gable wall dormers, rusticated sandstone foundations/sills/arches, watertable, 9-ft first story, relief stringcourse, corbelled chimneys, painted gingerbread, leaded stained glass. Groups: A 414 Diocletian+veranda, B 413/419 basket-handle attic windows, C 2103/2109 Diocletian, D 2115-2121 wood-faced gables/rectilinear windows/dormer walls.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[79002613]: PARTIAL: three large candidates 07759b04-fcc5-45bc-849e-7064121e90fa v3, fcc4dca5-d0df-4f17-8d1c-370ace6d5d6f v3, 13b9a2f6-cec3-4402-873a-b16fc5e35894 v3, each 91.1 m2, polygon-overlap 1.00, approx 12.4x7.5 m in a row along Evans Ave, modelled as three cottages without assigning street addresses; other six of nine cottages NOT modelled; two small 38.6 m2 candidates treated as likely outbuildings, not modelled. footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean of all modelled footprints, unverified.

## Stages

1 Massing: three brick cottages, steep gables, front porches, side dormer-wall bays, chimneys. 2 Openings: doors/front windows, group attic windows (rectilinear, Diocletian arch, basket arch), side/dormer-wall windows, porch columns/rails. 3 Materials: sandstone base/stringcourse/eave bands, arch transoms, barge brackets, wood-faced gable panel. Brick texture carries red-brick colour.

## Palette / heights

Eave 5.0 m, total 9.2 m, estimated from nomination/photos (see sculpt.py NOTE); pending judge.

## Gaps / unmodelled complex members

PARTIAL 3 of 9 cottages; addresses unassigned and group variations applied defensibly, not per-address; six cottages, outbuildings/garages and 414 veranda/loggia unmodelled. No Mapillary needed; NPS photos sufficient.

## Stage-5 fix (2026-12-31, held pending re-judge)

Candidate now equals `rounds/stage-5.gltf` (stage 1-3 rounds unchanged; final `sculpt.py` builds stage 5 only). Porches rebuilt as frame gabled/pedimented porches with frieze, gingerbread brackets, turned-collar columns and balustrade; wood-faced gable now pale painted wood with siding lines and a rectilinear window (not a dark glazing panel); added dormer-wall windows, extra front bay light, Diocletian attic flanks, basket-arch sill, stained-glass transoms, sandstone window arches/sills, thicker stringcourse/battered base, stepped bargeboard trim and corbelled chimney caps with pots. Still PARTIAL `one-of-several` 3 of 9 cottages: the other six (L-plan/mirror 414) have no assigned footprints in this record and none were invented; addresses remain unassigned. FOOTPRINTS/anchor unchanged. Render re-checked against Evans Ave row photo 1 and porch photo 3.

## Judge reviews

# JUDGE — 79002613 Keefe Row (stage 3)

Independent judge (did not sculpt). Read SKILL.md/README, building README/render, nomination Section 7 (incl. groups A-D) and photos from Wyoming NPS cache. Candidate == stage-3 verified: sha256 `919601e94231780fe4ccb3aa2b64ab0a653ee0333719fb2322b771d0269ec51f` for both files.

## Identity / footprintProblem
Modelled cottages are recognisably Keefe-type (1.5-story red brick, steep gables, porches, chimneys), but footprintProblem: `one-of-several` — PARTIAL 3 of 9 contributing cottages only, addresses unassigned, group variations applied defensibly not per-address; L configuration (8 cottages, two sides of Block 236) plus mirror 414 E.22nd absent. Partial cannot pass on component quality alone.

## Scores (0-5)
- Massing/roof: 3.0 — steep gables/ridge height, dormer-wall bays, chimneys plausible per cottage; row rhythm/L-plan of nine not represented.
- Openings/bays: 2.5 — door + one front window + attic window per cottage is sparser than photos (bay/dormer-wall windows, Diocletian/basket-handle attic lights, stained-glass transoms); right cottage wood-faced gable renders as one giant dark window panel — detail regression.
- Features: 2.5 — porches are curved/hip slabs, not small frame gabled/pedimented porches with turned columns/gingerbread (photos 3,7); 414 veranda/loggia absent; bargeboards/corbelled chimneys barely legible.
- Materials/color: 3.5 — red brick, sandstone base/stringcourse bands, dark shingle roofs match nomination.
- Footprint fit: 2.0 — three 91.1 m2 Evans Ave footprints fit those cottages, but 6 of 9 cottages missing and identities unassigned.

Mean: 2.70. Verdict: **HELD** — below pass bar (mean >=3.5, no category <3, footprint >=3) and partial (3/9).

## Largest discrepancy
Incompleteness itself: Keefe Row's significance is nine cottages in L/mirror arrangement with four group variants; model shows three unassigned cottages, so the row — the listed resource — is not modelled.

## Stage-5 fixes
1. Model remaining six cottages (find/assign footprints per address/group A-D) or keep explicit partial/held status; do not pass as Keefe Row complete.
2. Fix wood-faced gable panel so it reads as painted wood gable with rectilinear window, not giant glazing.
3. Rebuild porches as frame gabled/pedimented porches with columns/balustrade/gingerbread; add dormer-wall/bay windows and Diocletian/basket-handle attic lights per group.
4. Strengthen sandstone sills/arches, stringcourse relief, corbelled chimneys; re-render Evans Ave row viewpoint (photo 1).

## Stage-5 re-judge (independent, did not sculpt/fix)
Candidate==stage-5 verified md5 `973eb25a8caff35f357ad5b896b25490` (stage-3 differs). Completeness audit first: PARTIAL 3 of 9 cottages; six cottages incl. L-plan/mirror 414 unmodelled, addresses unassigned, none invented.
Identity/footprintProblem: Keefe-type cottages confirmed; `one-of-several`.
- Massing/roof: 3.0 — steep gables, dormer-wall bays, chimneys per cottage; nine-cottage L/mirror row absent.
- Openings/bays: 3.5 — extra bay/dormer lights, Diocletian/basket attic forms, rectilinear wood-gable window now reads correctly.
- Features: 3.5 — frame gabled porches with columns/balustrade/gingerbread, sandstone arches/sills, corbelled chimneys; dotted barge/stringcourse trim slightly over-regular.
- Materials/color: 3.5 — red brick, pale sandstone, dark roofs, pale wood gable.
- Footprint fit: 2.0 — three Evans Ave footprints fit those cottages; 6/9 missing, identities unassigned.
Mean: 3.10. Verdict: **HELD** — bar mean>=3.5, no category<3, footprint>=3; partial cannot pass on component quality alone.
Largest discrepancy: incompleteness itself — listed resource is nine cottages in L/mirror arrangement, model shows three.
Regression check: no regression — giant dark wood-gable glazing and hip-slab porches fixed; openings regular.
