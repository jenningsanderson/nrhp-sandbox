---
nrhp_ref: '96001633'
name: Roosevelt School
state: wyoming
county: Natrona
city: Casper
address: 140 E. K St.
gers_id: 4b636f8d-1bab-4faa-b232-88b020a9c721
status: held
footprint_problem: wrong-shape
lon: -106.3240819
lat: 42.861392
eave_height_m: 9.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001633.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001633.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001633
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3240819
  lat: 42.861392
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 3
  footprint_wkb_hex: 0103000000010000000f000000fd67cd8fbf945ac0ad6a4947396e4540a01518b2ba945ac06c7bbb25396e45405f268a90ba945ac048c2be9d446e454012bd8c62b9945ac078465b95446e45405a83f755b9945ac051a04fe4496e45402d060fd3be945ac0c2137afd496e4540fe8172dbbe945ac0e294b9f9466e4540861dc6a4bf945ac0b2101d02476e4540569929adbf945ac0e9b985ae446e454099bc0166be945ac0183e22a6446e454051f69672be945ac0b05758703f6e45409888b7cebf945ac080d3bb783f6e454050c24cdbbf945ac058a835cd3b6e454015aa9b8bbf945ac0882cd2c43b6e4540fd67cd8fbf945ac0ad6a4947396e4540
  bbox:
  - -106.3242111
  - 42.8611183
  - -106.3237991
  - 42.8616333
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 96001633 - Roosevelt School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view (east front + south side), matching nomination front/side photos) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched sequentially (paced) to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, exterior photos viewed. 1922 south wing / 1924 centre+north wing red-brick school, central-block-with-wings, original 135 ft 5 in along east/west elevations x 70 ft 8 in along north/south (41.3x21.5 m), entered between two levels. East: projecting centre/portico effect, concrete steps, hipped-tile canopy, double doors+sidelites+pilasters, two windows above, limestone ROOSEVELT SCHOOL panel, parapet as plain pediment, brick frieze with plaster diamonds round building, limestone coping; east wings two window groups/level (south groups of 3, north groups of 4 narrower), concrete footing sill. South mirrors east (original main entrance, name stone, windows only above canopy, recessed diagonal/diamond ornamental brickwork on wings). West: later admin/elevator addition stepped 2-to-1 story, groups of 3 south / 4 north, service doors. North: 1959 non-contributing gym/auditorium + foyer obscuring original north ground level. Tall chimney in photos. Photos viewed: east front/entrance, south side, west rear (1994).

## Match decision / footprintProblem evidence

REASSIGNED from extracts/address: NRHP point (-106.32428, 42.86629) sits ~545 m north of the school; its score-0 candidates (nearest houses 277 m south) are not the school and were rejected. Published address coordinates 42.86139,-106.32389 (140 E. K St.) land on Overture footprint 4b636f8d (unnamed, OSM+Microsoft ML, bbox 33.7x56.9 m), whose outline decomposes into original 41.3x21.5 m block + north gym block + west addition exactly as Section 7 describes; accepted on address+plan+orientation (east front, south entrance side, gym north). footprintProblem: wrong-shape (single allowed value; stepped union of original+gym+west addition in one polygon, masses modelled separately inside it). Anchor is merged-ring vertex-mean, unverified; NRHP point is erroneous and was not used.

## Stages

1 Massing: original block, projecting east/south centres, north gym + foyer link, stepped west addition, chimney. 2 Openings: east groups of 3 (south) / 4 (north) both levels, east+south entrances with steps/hipped canopies/paired windows above, west groups/service doors, addition windows/entrance, gym sparse windows/door. 3 Materials: frieze band, limestone coping, concrete footing, pediment caps, name panels (unlettered), entrance pilasters, south diamond-brickwork discs, gym coping. Render viewed against nomination photos: massing, bay rhythm and signature features read correctly at stage 3.

## Palette / heights

Red brick, limestone trim/coping, dark sash, grey flat roofs, tile canopies. Heights photo-estimated: parapet 9.2 m, centre pediment 10.6 m, gym 7.4 m, chimney 15.5 m.

## Gaps / unmodelled complex members

Plaster-diamond frieze pattern and diagonal diamond brickwork approximated (band/discs); name lettering unmodelled; gym interior/foyer and modular classrooms (non-contributing, across alley) not modelled; original north elevation behind gym not separately detailed. No Mapillary needed.

## Judge reviews

# Judge review — 96001633 Roosevelt School (Natrona County, WY)

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
Section 7 summary + nomination photo list (east front/entrance, south,
west rear, 1994), `render.png` (SE view), `sculpt.py` palette/geometry.
Cream wall wash in render is a render artifact; glTF wall factor
[0.34,0.17,0.12] red brick scored as such.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
candidate.gltf == rounds/stage-3.gltf verified (sha256 e358758a…, cmp identical).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: **HELD** (mean 3.20 < 3.5; ship-everything, needs another fix round).

Identity: accepted on address+plan, not NRHP point — NRHP point sits ~545 m
north (erroneous, correctly unused); published 140 E. K St. coordinates land
on this footprint, whose outline decomposes into original 41.3x21.5 m block
+ north 1959 gym + west addition exactly as Section 7 describes, east front /
south entrance side / gym north. Anchor (merged-ring vertex-mean) unverified.
footprintProblem: `wrong-shape` (single allowed value; assessed: the polygon
is the stepped union of original+gym+west addition, so its outline does not
match the original school's rectangle — wrong-shape, not merely too-big;
"merged-footprint" is not an allowed value and must be replaced, not invented
around). Masses are modelled separately inside it, which keeps fit at 3.0.

## Largest discrepancy

The north gym block renders as a large blank grey slab with a single door,
dominating the SE view and reading as an unmodelled warehouse mass rather
than the documented gym/foyer; combined with the solid cream frieze band
(plaster-diamond pattern lost) and south diamond brickwork rendered as a
regular grid of pale polka-dot discs, the identity features read as
approximation, not the documented ornamental brick school.

## Regression / detail check

Stage 1->2->3: original block + east/south projecting centres + gym +
stepped west addition + chimney retained; stage 2 adds correct window
groups (3 south / 4 north), entrances with steps/hipped canopies; stage 3
adds frieze/coping/footing/pediments/name panels. No massing regression,
but stage-3 detail defects: diamond discs are over-regular and wrong in
character (recessed diagonal brickwork, not applied discs), frieze is a
heavy solid band, name panels unlettered, pediment caps small/flat.

## Specific fixes for next round

1. Gym: add documented foyer link, window rhythm and coping contrast so it
   reads as 1959 gym/auditorium, not blank slab; verify west addition
   legibility in a west render.
2. Replace diamond discs with recessed diagonal/diamond brickwork panels
   (darker brick, flush), and break frieze band into plaster diamonds on brick.
3. Strengthen east/south pediments + entrance pilasters/canopies; letter or
   recess name panels.
4. Replace footprintProblem "merged-footprint" with `wrong-shape` in
   README/index/glTF extras (coordinator/sculptor; judge touched JUDGE.md only).

## Re-judge (stage 5)

Independent re-judge, not the sculptor; did not sculpt or fix. Evidence:
README stage-5 note and Section 7 summary (1922/1924 red-brick school,
original 41.3x21.5 m central-block-with-wings, east projecting centre with
hipped-tile canopy, paired windows, limestone ROOSEVELT SCHOOL panel and
plain pediment, brick frieze with plaster diamonds, limestone coping, east
window groups of 3 south / 4 north, south mirror entrance with recessed
diagonal/diamond ornamental brickwork, stepped west addition, 1959 north
gym/auditorium + foyer, tall chimney), `sculpt.py` stage-5 geometry,
`render.png` (SE view, viewed), and prior stage-3 judge (HELD, mean 3.2).
No Overpass used. Verified `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf`
(sha256 89f2f4a7080d28a6f0e09cbbfc428d926adba169ae8681d5c174c917b963a78c).

Identity: accepted on address+plan, not the NRHP point — the NRHP point
sits ~545 m north (erroneous, correctly unused); the 140 E. K St. position
lands on footprint 4b636f8d-1bab-4faa-b232-88b020a9c721, whose outline
decomposes into the original block + north gym + west addition as Section 7
describes. Anchor (merged-ring vertex-mean) unverified.

footprintProblem: `wrong-shape` (single allowed value, now corrected in
README/sculpt.py/glTF extras; the polygon is the stepped union of
original+gym+west addition, masses modelled separately inside it).

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.0 |
| **Mean** | **3.4** |

Verdict: HELD — pass-bar assessment: mean 3.4 < 3.5 (no category < 3 and
footprint 3.0 >= 3), so the pass bar (mean >= 3.5, no category < 3,
footprint >= 3) is not met, narrowly. Ship-everything: ships with honest
quality noted and held for another improvement round, not withheld.

## Largest remaining discrepancy

The gym/foyer is no longer a blank slab — high window rhythm, pilasters,
glazed foyer link and coping contrast are present in the SE render — but
that fenestration is inferred (exact gym fenestration is not in the
nomination photos, as sculpt.py labels it), so the north block's identity
detail rests on invention rather than evidence. Secondary: name panels are
recessed with lettering ticks, not lettering; pediments remain shallow;
the south diamond brickwork is now flush recessed diamonds (correct in
character, still a regular lattice) and the frieze is brick with plaster
diamond ticks (correct in kind, small at render scale); brick reads dark
and flat; the original north elevation behind the gym is not separately
detailed.

Regression check: stage 3 -> 5 compared via README/sculpt.py/render.
Original block, east/south projecting centres, gym, stepped west addition
(now with upper window rhythm, coping and entrance canopy) and chimney are
retained; east groups of 3/4 and the south blank ornamental wings stay
correct and regular, with no over-complicated windows, no invented dormers
or spire, and no massing regression. The stage-3 defects (blank gym, solid
cream frieze, polka-dot discs, unlettered panels, invalid footprintProblem
value) are each addressed in kind.
