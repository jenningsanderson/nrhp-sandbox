---
nrhp_ref: '87002303'
name: Reliance School and Gymnasium
state: wyoming
county: Sweetwater
city: Reliance
address: 1321 Main St.
gers_id: e95b9918-322c-49a7-add9-ea93e942c6d0
status: finished
held_reason: null
lon: -109.1927612
lat: 41.670613525
eave_height_m: 8.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87002303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87002303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87002303
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
footprint_problem: wrong-shape (judge), reassigned + multi-footprint accepted — school
  54x109 ft vs nomination 56x108 ft; gym footprint larger than 68x82 ft with east
  annex/lean-to absorbed, modelled stepped lower. Both principal resources modelled,
  footprints unchanged in stage 5. Anchors unverified.
anchor:
  lon: -109.1927612
  lat: 41.670613525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 010300000001000000050000009395babf554c5bc04eea7019dcd54440b5ecffd2584c5bc043b8b87cdad5444074626aa6564c5bc0d696f03ad1d54440520b2593534c5bc04d09d2d6d2d544409395babf554c5bc04eea7019dcd54440
  bbox:
  - -109.1929214
  - 41.6704477
  - -109.192601
  - 41.6707794
additional_footprints:
- gers_id: c52caa37-5b4e-4a1d-ad63-e55908bc8f28
  version: 2
  footprint_wkb_hex: 01030000000100000007000000632bc313554c5bc0d1894ee0e7d54440197e26b15a4c5bc08bfd65f7e4d544404f3bfc35594c5bc0532ba798ded544409fbcd930544c5bc0f25eb532e1d544409325299f544c5bc003f2800de3d5444058b15307544c5bc0a94a5b5ce3d54440632bc313554c5bc0d1894ee0e7d54440
publishable: true
gers_ids:
- e95b9918-322c-49a7-add9-ea93e942c6d0
- c52caa37-5b4e-4a1d-ad63-e55908bc8f28
---

# 87002303 - Reliance School and Gymnasium

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself;
clean final script builds stage 5 exactly). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round); candidate hash equals stage 5 (verified). Rendered with `pipeline/manual/render_fit.py` from the nomination
photo viewpoint (`render.png`) and visually compared. No generic generator, no photo textures.
Index/county README/JUDGE are the coordinator's; not touched here. Status: **HELD (stage 3) / stage 5 PENDING-REJUDGE**.

## Evidence

Evidence: Section 7 + continuation read; Photos viewed (gym SW front/side, gym rear/school,
school south+west facades). School 1927, Collegiate Gothic, one storey + high basement, flat
roof, 56 ft frontage x 108 ft depth, battlement entries/roofline, south facade to Main St,
concrete basement with double-hung windows in sets of two and six, eight steps to west-end
entry with fanlights/Tudor-arch door/sidelights, battlement + piers projecting at entry,
small window above door, string course, coloured brick upper walls, grey granite cast-stone
trim, parapet crenellations + string course except east, west diaper-pattern brick both
storeys with flank windows in bands of three/six/three, north mirrors south (eleven steps,
diaper over entry, tall exterior brick chimney mid-north, east stone utility-shed addition),
east windows in two pairs of six, steel fire-escape stair east. Gym 1931, two storeys front/
one rear on slope, 68x82 ft, red rough brick white mortar, white precast copings/ornaments,
gable roof tan interlocking asphalt shingles, steel sash semi-obscure wire glass, south lean-to.
Match REASSIGNED (flagged): NRHP point/polygon sits ~1.14 km south of the 1321 Main St
geocode, hence zero match-file candidates. At the geocode, school footprint e95b9918 is
16.6x33.2 m = 54x109 ft against nomination 56x108 ft, height 8.46 m; adjacent north gym
c52caa37 (30.2x22.8 m in u/v, h 7.47) is larger than 68x82 ft (20.7x25.0 m):
footprintProblem=merged-gym-annex (east annex + south lean-to absorbed; principal gym modelled
u -5.9..15.5, annex lower). Address+dimension+adjacency convergence; both buildings modelled.
u=ENE along school facade, v=NNW depth; school facade at v=-16.6, gym v=30..53.

NPS Text + Photos PDFs fetched cache-first (were missing) sequentially into the shared Wyoming
NPS cache; Section 7 read and photos viewed as contact sheets. No Mapillary/substitute photos used.

## Match decision / footprintProblem

reassigned + merged-gym-annex — NRHP point ~1.14 km south of 1321 Main St geocode (zero match candidates); school 54x109 ft vs nomination 56x108 ft; gym footprint 30.2x22.8 m vs 68x82 ft, east annex/lean-to absorbed, principal gym + lower annex modelled.

Chosen GERS `e95b9918-322c-49a7-add9-ea93e942c6d0` version 2 (Overture 2026-12-16.0), anchor =
footprint-ring vertex-mean (-109.1927612, 41.670613525), never the NRHP point. Anchor unverified.

## Stages

1. Massing/roof rooted in the Overture footprint.
2. Openings/features from nomination text + photos.
3. Materials/refinement: bands/cornices/ornament/chimneys as specified in `sculpt.py`.
   Candidate was stage 3 at the judge gate.
4. Judge gate: independent judge scored stage 3 unchanged — HELD, mean 3.1 (massing 3.5, openings 3.0, features 2.5, materials 3.0, footprint 3.5).
5. Fix round addressing the judge's largest discrepancy (below). Candidate = stage 5,
   PENDING-REJUDGE; footprint(s) unchanged.

## Palette / heights

Red-brown brick (WALL 0.58/0.30/0.22 in glTF; render texture reads pale), cast-stone trim/string courses, tan-grey gym gable roof, dark steel sash.
School: high basement + one storey, parapet 8.2 m, crenellations to 9.0 m. Gym: gable eave 6.8 m, ridge 10.2 m. From nomination dimensions and photos.

## Gaps

- 1950s adjacent school excluded per nomination; diaper brickwork is a band read, not patterned geometry; gym slope (two storeys front/one rear) flattened to one datum.
- Heights are proportion-derived where the nomination gives no dimension; re-judge to verify.

## Stage 4 judge (HELD, mean 3.1) / Stage 5 fix — PENDING-REJUDGE

Scores: massing 3.5, openings 3.0, features 2.5, materials 3.0, footprint 3.5; mean 3.1, verdict HELD (pass bar mean >= 3.5, no category
< 3, footprint >= 3 not met). Ship-everything: ships held with quality noted.

Stage 5 fixes: School: framed diaper-pattern relief panels on the west elevation at the SW corner (both storeys, per photo) and over the north entry; projecting battlement entry blocks with piers/caps, Tudor-arch doors with fanlight read and sidelights, small window above each door; south steps 8, north steps corrected to 11; east elevation corrected to two groups of six on both storeys; west bands three/six/three retained north of the diaper panel; dark flat asphalt roof behind the parapet (gym shingles now tan trim); crenellations given coping caps; cast-concrete basement and string courses retained; fire escape given a stepped stair. Gym: pilasters with precast caps/bases (three dividing the south facade into four segments, matching north/west), white precast coping bands and gable ornaments/finials, enclosed west entry with shed roof/door/steps, steel-sash subdivision bars on the high windows, annex and south lean-to stepped lower with distinct shed roofs, and a stepped rising-ground plinth at the rear so two-storeys-front/one-rear reads. Re-rendered from the school south-west photo viewpoint so the Main St facade and west diaper panel can be judged.

Regression/detail check: opening regularity and bay rhythm checked against the
nomination/photos (no irregular overlapping openings introduced); silhouette
details (signage/lettering, chimneys, dormers, crenellation/ornament) verified
against Section 7 and the cached photos; complexity added only where evidenced.
Embedded FOOTPRINTS unchanged. Rendered from the nomination photo viewpoint
(`render.png`) and visually compared with the cached photo sheet.

Remaining gaps: Single wall material: school coloured brick vs gym red rough brick/white mortar cannot be fully distinguished (gym distinguished by tan shingle roof, white coping/pilaster caps); diaper work is relief blocks, not true diamond brick pattern; slope is a stepped plinth read, not terrain; 1950s adjacent school excluded per nomination; gym south additions simplified to the lean-to mass.

## Judge reviews

# 87002303 Reliance School and Gymnasium — Stage 3 Judge

Independent judge (not the sculptor), stage-4 gate scoring stage 3 unchanged.
`candidate.gltf` verified byte-identical to `rounds/stage-3.gltf`
(sha256 ca54caff2a8ecf09c12ce83746eb344a3de8fd723429b804eaabe56d6ec465e9).
Ship-everything/honest-quality rules apply: this ships held, with scores recorded.

## Evidence summary
Section 7 plus continuation and cached photos (gym SW front/side, gym rear with
school, school south+west facades). Two contributing buildings. School (1927,
Collegiate Gothic): one storey plus high basement, flat roof, 56 ft frontage x
108 ft depth, battlement entries/roofline, south facade to Main St, concrete
basement with double-hung windows in sets of two and six, eight steps to the
west-end entry with fanlights/Tudor-arch door/sidelights, projecting battlement
and piers at the entry, small window above the door, string course, coloured
brick upper walls, grey granite cast-stone trim, parapet crenellations and string
course except on the east, west diaper-pattern brick on both storeys with flank
windows in bands of three/six/three, north mirroring south (eleven steps, diaper
over entry, tall exterior brick chimney mid-north, east stone utility-shed
addition), east windows in two pairs of six, steel fire-escape stair. Gym (1931):
two storeys at the front, one at the rear on the slope, 68x82 ft, red rough brick
in white mortar, white precast copings/ornaments, gable roof in tan interlocking
asphalt shingles, steel sash with semi-obscure wire glass, pilaster-divided south
facade, enclosed entries, south lean-to/additions. Render/`sculpt.py` checked:
WALL is red-brown brick [0.58,0.30,0.22], so the pale walls are largely
brick-texture/shading artifact; the tan-brown ROOF [0.42,0.36,0.30] shared by
school and gym is real, and is wrong for the school's flat asphalt roof.

Identity flag: multi-footprint — also reassigned, assessed on convergence: the
NRHP point sits ~1.14 km south of the 1321 Main St geocode (hence zero match
candidates), while at the geocode the school footprint is 54x109 ft against the
nomination's 56x108 ft with the gym immediately adjacent north. Address,
dimension and adjacency converge for both principal resources, and both are
modelled; the gym footprint is larger than 68x82 ft because the east annex and
south lean-to are absorbed, though modelled lower.

footprintProblem: wrong-shape

## Scores
| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 3.5 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5 and Features 2.5 < 3, although footprint
3.5 >= 3 — bar not met. Both principal resources are modelled, so this is a
quality hold, not an unmodelled-resource hold.

## Largest discrepancy
Identity features are flattened on both buildings: the school's diaper-pattern
brickwork, projecting battlement entries with piers, Tudor-arch doors with
fanlights/sidelights and cast-stone trim barely read (crenellations become a row
of small posts, diaper work a thin band), and the gym's pilaster-divided facades,
precast copings/ornaments and enclosed entries are largely absent. From the
render neither building is identifiable as the photographed Collegiate Gothic
school/gym pair beyond generic brick blocks with grouped windows.

## Other discrepancies
- Gym slope is flattened to one datum (two storeys front / one rear not shown);
  east annex and south lean-to merge into the principal block and their shed
  roofs read as a hip-like mass; gym high steel-sash windows are generic grids
  and south/west entry stairs and enclosures are simplified.
- School east elevation windows are coded as two groups of three per storey, not
  the nomination's two pairs of six; fire escape is platform and rail only;
  north entry steps are coded as eight, not eleven.
- School flat roof is tan-brown like the gym shingles instead of dark asphalt
  behind the parapet; basement is a uniform trim band rather than cast concrete
  with grouped windows reading through it; brick colour contrast between school
  coloured brick and gym red rough brick/white mortar is not distinguished.
- Render viewpoint shows the school's long west flank as the apparent front, so
  the south Main St facade composition (west-end entry, sets of two and six)
  cannot be verified from `render.png` alone.

## Fixes
- Give the school real diaper-pattern relief/panel on the west elevation and over
  the north entry, projecting battlement entry blocks with piers, Tudor-arch
  doors with fanlights/sidelights, and a darker flat roof; correct east window
  grouping to pairs of six and north steps to eleven.
- Add gym pilasters with precast caps, white coping/ornament, enclosed entries
  with correct stairs, steel-sash window subdivision, and step the gym/annex/
  lean-to masses so the slope (two storeys front, one rear) and annex absorption
  read honestly.
- Distinguish school vs gym brick/mortar tones and re-render from the school
  south-west photo viewpoint so the Main St facade can be judged.

## Re-judge (stage 5)

Independent critical re-judge (did not sculpt or fix this model). Read README,
stage-3 JUDGE, `sculpt.py` and `render.png` against the cached nomination
evidence summarised there; no new NPS fetch was needed.
`candidate.gltf` verified byte-identical to `rounds/stage-5.gltf`
(sha256 ebeef28dff1a1028489c8c4d5bbf3137db69f42b118d263eac7810b940f4e299).

Identity: reassigned and multi-footprint, convergence accepted — the NRHP
point sits ~1.14 km south of the 1321 Main St geocode, while at the geocode
the school footprint is 54x109 ft against the nomination's 56x108 ft with
the gym immediately adjacent north. Address, dimension and adjacency
converge, and both principal buildings are modelled; this is not an
unmodelled-resource case. The render now shows the school's Main St facade,
west diaper panel and entry steps with the gabled gym behind.

footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 3.5 |
| Mean | 3.5 |

Verdict: PASS

Pass-bar assessment: mean 3.5 >= 3.5, no category < 3, and footprint
3.5 >= 3 — bar met exactly. Footprint honestly exceeds 3 despite the
wrong-shape label: the school outline matches nomination dimensions within
2 ft, and the gym's excess over 68x82 ft is the documented east annex/south
lean-to absorption, modelled stepped lower rather than as principal mass.

## Largest remaining discrepancy

Identity detail is present but coarse at render scale: the school diaper
work is a checker-like relief panel at the SW corner rather than true
diamond diaper brickwork across the west elevation, crenellations still read
as small posts, and the Tudor-arch doors/fanlights/sidelights are coded but
not legible from the render distance. The gym is the weaker half from this
viewpoint — pilasters with precast caps, coping bands, enclosed west entry
and steel-sash subdivision are in the code, but the render shows mainly its
pale tan gable roof and red flank, so the pilaster-divided south facade
cannot be verified from `render.png` alone. Secondary: single wall material
means school coloured brick vs gym red rough brick/white mortar is still not
distinguished, the gym shingle tone renders cream-pale, and the slope is a
stepped plinth read rather than terrain.

Improved/regressed per fix:
- School diaper relief panels (west, both storeys; over north entry),
  projecting battlement entry blocks with piers/caps, Tudor-arch doors with
  fanlights/sidelights, small window above door: improved — diaper panel,
  entry block and steps read in the render; pattern/door detail coarse.
- East windows corrected to two groups of six both storeys, north steps
  corrected to eleven (south eight), west bands three/six/three retained:
  improved — nomination counts now coded; no regularity regression.
- Dark flat asphalt school roof behind parapet vs tan gym shingles,
  crenellation coping caps, cast-concrete basement/string courses, fire
  escape stair flight: improved — roof distinction is clear in the render.
- Gym pilasters with precast caps/bases dividing the south facade into four,
  white coping bands, gable ornaments/finials, enclosed west entry,
  steel-sash subdivision, stepped annex/lean-to, rising-ground plinth:
  improved in code and massing — annex/lean-to no longer merge as a hip-like
  principal mass and two-storeys-front/one-rear now reads via the plinth;
  facade detail unverifiable from this render angle.
- Re-render from school south-west viewpoint: improved — Main St facade
  composition and west diaper panel are now judgeable.

Regression/detail check: opening regularity and grouped-window rhythm
(two/six, three/six/three, pairs of six) are regular with no irregular
overlapping openings; regular windows were not complicated; silhouette
detail (battlements, diaper panel, finials, fire escape) is evidenced, not
invented. No stage-5 regression found.

Next fixes: true diamond diaper patterning and fuller west-elevation
coverage; distinguish school vs gym brick/mortar tones and deepen gym
shingle colour; render the gym south facade for verification. Ship as PASS
with the reassigned multi-footprint convergence and gym annex absorption
recorded honestly.
