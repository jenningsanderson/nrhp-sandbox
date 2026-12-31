---
nrhp_ref: '86002329'
name: Stone Wall Ranch
state: wyoming
county: Carbon
city: Savery
address: approx. 1.5 miles east of Savery on Highway 70
gers_id: 43097d45-0021-4812-ba71-68d25df0913a
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
footprint_evidence: top candidate 43097d45 unnamed (153.9 m from NRHP point, 113.1
  m2, polygon-overlap 1.00, only candidate inside NRHP polygon, 8.9x12.6 m = square
  main house plus front/rear porches); modelled as 1916 main ranch house, one of 5
  contributing buildings
lon: -107.4204027
lat: 41.0207485
eave_height_m: 3.5
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002329.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002329.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002329
sculpt: sculpt.py
anchor:
  lon: -107.4204027
  lat: 41.0207485
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 4
  wkb: 0103000000010000000500000013656f29e7da5ac044786ae4a9824440d6e7c5e4e8da5ac0dfe00b93a9824440eecd6f98e8da5ac010b9cfe0a582444060ebaddce6da5ac00a100533a682444013656f29e7da5ac044786ae4a9824440
  bbox:
  - -107.4204647
  - 41.0206872
  - -107.4203407
  - 41.0208097
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002329 - Stone Wall Ranch

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` retained as judged plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage-5 fix round), publishable false.

## Evidence (nomination Section 7 + continuation read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 and continuation sheets read, photos viewed (ranch house front facade looking SW, east side facade, homestead cabin and ice house, barn, corrals and stonewall). The listing is a ranch complex: 5 contributing buildings (1916 main house, 1873 Reader log cabin, ice house, ca. 1872 log outbuilding, bank barn with catslide roof) plus contributing corrals (1 structure), spread over 20 acres between the Little Snake River and the sandstone "Stone Wall". Modelled building is the main ranch house only: two-story square-plan ornamented concrete block, rock-face first story with watertable over sandstone/cement foundation, shingled second story in a prominent gable roof, four hipped dormers on east/west elevations, enclosed front and rear porches on four concrete-block pilasters each, curved bow face with two sash windows and recessed vent in the front gable, double-hung sash, two gable-end chimneys.

## Match decision / footprintProblem evidence

Scrutinized weak top candidate: `wyoming-matches.json` records[86002329] candidate 43097d45-0021-4812-ba71-68d25df0913a v4 is unnamed and 153.9 m from the NRHP point, but it is the only candidate with polygon-overlap 1.00 (inside the NRHP polygon; the other four have no overlap evidence), and its 113.1 m2, 8.9x12.6 m frame dimensions fit a square-plan house with enclosed porches front and rear. The eastern candidates (629.7 and 305.7 m2, across the drainage) are barn/modern scale, and the northern pair (193.2/101.2 m2) sit outside the polygon toward the corrals/escarpment. Identity as the main house is defensible on polygon + plan, not certain -- no name confirmation. footprintProblem: `one-of-several`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: square main block, steep gable ridge N-S, enclosed porches north/south with shed roofs. 2 Openings: porch window rows and doors, bow-gable sash and vent, east/west sash, four hipped dormers, gable-end chimneys. 3 Materials: watertable/foundation bands, porch pilasters and steps, gable trim boards. Render (NE, front + east side) viewed against the front-facade and east-side photos: gable, dormers, enclosed porch and pilasters read; stone texture carries the concrete-block colour (shingled upper story is lighter in photos than the single wall material allows).

## Palette / heights

Grey-tan rock-faced concrete block (stone texture), dark asphalt-shingle gable/porch roofs, pale trim, dark glazing. Heights from photos: first-story eave 3.5 m, ridge 7.7 m, chimneys 8.0 m.

## Gaps / unmodelled complex members

Reader cabin, ice house, log outbuilding, barn, corrals and the stonewall itself are unmodelled contributing members -- this model is the main house only, and its identity rests on polygon/plan evidence above. Bow face flattened to the gable plane; Niagara Falls door glass not modelled. No Mapillary used; NPS photos were sufficient for the house.

## Stage 5 fix round (pending re-judge)

Stage-3 judge: mean 3.00 HELD, footprintProblem `one-of-several`
(identity uncertain — label kept, no corroboration attempted here).
Fixes applied in `sculpt.py` (`build(5)`; stages 1-3 retained
byte-identical), candidate = `rounds/stage-5.gltf` (cmp-verified),
render re-made (NE, front + east side) and viewed against photos:

1. Materials split three ways: stone texture (carries colour) only on
   rock-face block first story, pilasters and sandstone foundation;
   pale trim for light shingled upper gable ends and white-sided
   enclosed porches; thin pale watertable distinct from foundation.
2. Four dormers hand-rebuilt as hipped dormers at photo scale (light
   cheeks/front, hipped caps); front bow face faceted in five
   light-shingle facets bowing proud of the gable, false horizontal
   trim boards dropped.
3. Porch glazing reduced to smaller separated sash with solid white
   siding below; east/west first-story sash kept at three per side
   per east-side photo. Bow sash sit on the angled facets, recessed
   vent centred above.

Unmodelled complex members and uncertain identity unchanged (above).

## Judge reviews

# Independent stage-3 judge — 86002329 Stone Wall Ranch, Savery

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (md5 `edcdd21d077c551b8027fb6deb9dc951`; sha256
`08b9730c8c1c859b17463c0c7f8216bd3a43dc56f4aebb266c7851568703df4e`).

## Evidence viewed

- Nomination Section 7 + continuation in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/86002329.txt`
  (Text/Photos PDFs alongside): ranch complex of contributing buildings
  (1916 main house, 1873 Reader log cabin, ice house, ca. 1872 log
  outbuilding, bank barn) plus corrals/structure over ~20-27 acres. Main
  house: two-story square-plan ornamented concrete block, sandstone/cement
  foundation with watertable, rock-face first story, shingled second story in
  a prominent gable roof, four hipped dormers on east/west elevations,
  enclosed front and rear porches on four concrete-block pilasters each,
  curved bow face with two sash windows and recessed vent in the front gable,
  double-hung sash, two gable-end chimneys.
- Nomination photos `86002329-sheet.jpg` (ranch house front facade looking SW:
  light shingled/clapboard upper gable, white-sided enclosed porch with stone
  pilasters and a row of windows; east side facade: rock-face block first
  story, two hipped dormers, porch ends; plus cabin/ice house, barn, corrals
  and stonewall views).
- `README.md`, `sculpt.py` (8.9 m square main block, eave 3.5 m, ridge 7.7 m,
  enclosed porches N/S to 12.56 m overall, four dormers, bow-gable sash/vent,
  chimneys, watertable/foundation bands, porch pilasters) and `render.png`
  (front + east side) viewed against the photos.

## Identity / footprint

Identity scrutiny (weak candidate): candidate
`43097d45-0021-4812-ba71-68d25df0913a` is unnamed and 153.9 m from the NRHP
point, so there is no name confirmation. In its favour: it is the only
candidate with polygon-overlap 1.00 (inside the NRHP polygon), and its
113.1 m2, 8.9 x 12.6 m rectangle fits a square-plan house with enclosed
porches front and rear; the eastern candidates are barn/modern scale across
the drainage and the northern pair sit outside the polygon toward the
corrals/escarpment. That makes "main house" defensible on polygon + plan
evidence, not certain — a modern or replacement house on the same site
cannot be excluded from this evidence alone. The model is the main house
only; the other contributing buildings/corrals are unmodelled.

footprintProblem: `one-of-several`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 2.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.0** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Materials: one dark grey-brown stone material carries the whole building,
where the photos show a clear three-part palette — rock-face block first
story, light shingled upper gable, and white-sided enclosed porches. In the
render the upper gable and porches read as dark masonry, the dormers read as
small gabled triangles rather than the hipped dormers in the east-side photo,
and the flattened bow face with its horizontal trim board does not read as
the curved bow with two sash and recessed vent.

## Fixes, in order

1. Split materials: light shingle/clapboard for the upper gable, white siding
   for the enclosed porches, rock-face block only on the first story and
   pilasters; keep the sandstone foundation/watertable distinct.
2. Rebuild the four dormers as hipped dormers at photo scale; curve or
   facet the front bow face and drop the false horizontal trim board.
3. Reduce porch glazing to the photo rhythm (smaller, separated sash with
   solid siding below) and check east/west sash count against the side photo.
4. Before any identity upgrade, corroborate the footprint against imagery/
   parcel evidence that this rectangle is the 1916 house and not a successor
   building; until then keep the one-of-several / uncertain-identity label.

---

# Independent stage-5 re-judge — 86002329 Stone Wall Ranch, Savery

Judge did not sculpt this model. Audit: `candidate.gltf` byte-identical to
`rounds/stage-5.gltf` (md5 `3ad2ae76e8ac206635842b1481dad3f3`, sha256
`c51bcfc2a0ad1127cf4196f1effcaf2964466933e263a3b8cd6dfad74bff9e24`, 139802 bytes);
stage-3 retained distinct (sha256 `08b9730c…df4e` as in stage-3 judge above).

## Evidence viewed
Nomination Section 7/continuation summary and photo sheet in Wyoming NPS cache
(`86002329-sheet.jpg`: front facade looking SW — light shingled upper gable,
white enclosed porch with large windows and stone pilasters; east side —
rock-face block first story, two hipped dormers; cabin/ice house, barn,
corrals/stonewall), `README.md` stage-5 fix notes, `sculpt.py` `build(5)`,
and stage-5 `render.png` (front + east side) compared with those photos.
No new NPS fetch, no Overpass.

## Identity / footprint
Unchanged and still uncertain: unnamed candidate
`43097d45-0021-4812-ba71-68d25df0913a`, 153.9 m from NRHP point, only
candidate inside NRHP polygon (overlap 1.00), 113.1 m2 8.9x12.6 m fitting
square house + porches. Main house only of 5 contributing buildings +
corrals; successor-building possibility not excluded, no corroboration added.

footprintProblem: `one-of-several`

## Scores
| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.0 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
mean 3.30 fails). Under ship-everything this HELD model still ships,
honestly labelled, identity-uncertain / one-of-several.

## Largest discrepancy
Identity/footprint uncertainty remains the cap, and in the render the
faceted bow reads as a flat pale panel with over-tall narrow sash rather
than the curved bow with two sash + recessed vent; dormers, though larger
and hipped-capped, still read shed-like with plain cheeks. Porch glazing
is now smaller/more separated than the large continuous porch windows in
the front photo.

## Regression check (stage 3 -> 5)
No massing regression: square block, steep gable, porches, chimneys and
three east sash retained. Materials clearly improved (2.5 -> 3.5: stone
only on first story/pilasters/foundation, pale upper gable and white
porches, distinct watertable); false trim boards dropped. Minor
over-correction on porch glazing noted above; regular windows stay regular.
Stage-3 mean 3.00 -> stage-5 mean 3.30.
