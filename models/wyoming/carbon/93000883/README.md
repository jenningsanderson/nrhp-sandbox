---
nrhp_ref: '93000883'
name: Union Pacific Railroad Depot
state: wyoming
county: Carbon
city: Rawlins
address: North Front and Fourth Streets
gers_id: d06e5a39-dd56-40cf-a6fe-037f888e90fc
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate d06e5a39 'Union Pacific Railroad Depot' (4.2 m
  from NRHP point, 704.5 m2, score 60.8, name-sim 1.00); 70x9.5 m outline is whole
  complex incl. flared eaves, north bay/tower notches track plan
lon: -107.2385177
lat: 41.7868972
eave_height_m: 4.9
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000883
sculpt: sculpt.py
anchor:
  lon: -107.2385177
  lat: 41.7868972
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000012000000810de3c949cf5ac08b6f287cb6e44440fed2a23e49cf5ac0638621cdb3e444408255f5f23bcf5ac054083fccb9e444400590357e3ccf5ac07cf1457bbce444400ee1f31e42cf5ac0e8f527f1b9e44440d252793b42cf5ac02a6fec7ebae44440e344059843cf5ac0dcbd37e1b9e444405573147b43cf5ac030044a54b9e444409c7e9aa443cf5ac0668dd541b9e444409690b4c043cf5ac0bf4868cbb9e44440d1a8651044cf5ac0bf1a56a7b9e4444084ac5dc944cf5ac030044a54b9e444408a9a43ad44cf5ac04289e0c9b8e4444024bb2dec44cf5ac013d731aeb8e44440f44d9a0645cf5ac0c5950e31b9e44440dc64541946cf5ac0b9d3e7b4b8e4444041727cfe45cf5ac007150b32b8e44440810de3c949cf5ac08b6f287cb6e44440
  bbox:
  - -107.2388787
  - 41.7867371
  - -107.238034
  - 41.787002
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000883 - Union Pacific Railroad Depot

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` retained as judged plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE** (stage-5 fix round), publishable false.

## Evidence (nomination Section 7 continuation read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed (NW front looking SW and SSE, main entrance, stepped-gable detail, track side looking NE, east end/south side looking west). One-story red battered-brick Richardsonian Romanesque depot: 1901 original 74x28 ft, west baggage/telegraph extension (1901-03), east Eating House (by 1912) joined by a 16 ft concourse; current structure 132x28 ft before the Eating House. Low quarried granite foundation painted white, stone belt course forming window sills, heavy stone lintels, 1/1 sash mostly with transoms, hip roof with flared eaves extending ~6 ft on wooden brackets (asphalt shingles replacing slate after 1941), central north entrance under a round stone arch with square pavilion-roofed tower, galvanized finial and three round-head upper windows, 16 ft squared bays either side of the tower, track-side telegraph bay rising above the roof with dual gables, Eating House stepped brick kitchen gable with central chimney and round false window, small circular east bay.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[93000883] top candidate d06e5a39-dd56-40cf-a6fe-037f888e90fc v2 named "Union Pacific Railroad Depot" (4.2 m, 704.5 m2, score 60.8, name-sim 1.00) -- identity firm by name and proximity; the 70x9.5 m outline covers the whole depot + concourse + Eating House including the flared eaves, and its north-side notches track the tower/bays. Walls are modelled inset from the eave outline. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: west extension, original depot, concourse and Eating House under flared hip roofs; central tower with pyramid roof and finial; squared bays; track telegraph bay; stepped kitchen gable; circular east bay. 2 Openings: arched main entrance, tower round-head windows, bay triple windows, north/track-side sash and doors, Eating House arched windows and round false window. 3 Materials: granite foundation and stone belt-course bands, eave brackets, tower corner piers, steps. Render (NE, north front) viewed against photos: long low brick mass, tower, bays and stepped gable read; brick texture carries the red wall colour.

## Palette / heights

Red battered brick (brick texture), dark asphalt-shingle hip roofs, pale stone foundation/belt course/trim, dark glazing. Heights from photos/documented plan: eave 4.9 m, hip ridge 7.6 m, tower finial 10.6 m.

## Gaps / unmodelled complex members

Single contributing building (complex modelled as one mass). Stone sculpture at tower window, vergeboard (removed after 1941) and boarded-window state not modelled; concourse arcade simplified. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix round (pending re-judge)

Stage-3 judge: mean 3.40 HELD, footprintProblem `none`. Fixes applied
in `sculpt.py` (`build(5)`; stages 1-3 retained byte-identical),
candidate = `rounds/stage-5.gltf` (cmp-verified), render re-made
(oblique north front) and viewed against photos:

1. Roof plane broken up: west extension (eave 4.35/ridge 6.55 m),
   original depot (4.9/7.55 m), concourse (3.9/5.35 m) and Eating
   House (4.65/7.15 m) differentiated; overhang pulled 1.55 -> 0.65 m
   so roof width equals the 9.5 m footprint width; eave brackets
   repositioned tight under each range eave, inside the footprint.
2. Entrance tower enlarged/raised (shaft to 9.15 m, pyramid cap,
   finial 11.4 m, stone band, larger arch + three round-head
   windows) standing clear of the ridge; stepped kitchen gable
   widened/raised (top step 9.7 m, stone coping, round false window
   enlarged); squared bays strengthened.
3. Concourse recessed and lowered with a readable arcade (columns +
   arches both faces) between depot and Eating House; wide baggage
   sliding door and Eating House arched entrance added per Section 7;
   telegraph-bay dual gables kept.

## Judge reviews

# Independent stage-3 judge — 93000883 Union Pacific Railroad Depot, Rawlins

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (md5 `5ee2b3f4c40530ccd46b4c2873437cf5`; sha256
`93d2b7f16f59799eb2b631ce97f1bce39c6f03f70f532643f0c444afc84dff18`).

## Evidence viewed

- Nomination Section 7 continuation in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/93000883.txt`
  (Text/Photos PDFs alongside): one-story red battered-brick Richardsonian
  Romanesque depot, 1901 original 74 x 28 ft, west baggage/telegraph
  extension (1901-03), east Eating House (by 1912) joined by a 16 ft
  concourse; current structure 132 x 28 ft before the Eating House. Low
  quarried granite foundation painted white, stone belt course forming
  window sills, heavy stone lintels, 1/1 sash mostly with transoms, hip roof
  with flared eaves extending ~6 ft on wooden brackets (asphalt shingles
  replacing slate after 1941), central north entrance under a round stone
  arch with square pavilion-roofed tower, galvanized finial and three
  round-head upper windows, 16 ft squared bays either side of the tower,
  track-side telegraph bay rising above the roof with dual gables, Eating
  House stepped brick kitchen gable with central chimney and round false
  window, small circular east bay. One contributing building.
- Nomination photos `93000883-sheet.jpg` (NW front looking SW/SSE with
  stepped gable and tower; main entrance with arch, tower and squared bays;
  stepped-gable detail with round false window; track side looking NE; east
  end/south side looking west): long low brick mass, prominent tower,
  strongly flared bracketed eaves, tall stepped gable.
- `README.md`, `sculpt.py` (west extension / original depot / concourse /
  Eating House as four hip-roofed masses, walls 8.2 m deep, eave 4.9 m, hip
  ridge 7.6 m, tower to 8.3 m with pyramid roof and finial to 10.6 m, squared
  bays, track telegraph bay, stepped kitchen gable, circular east bay,
  granite/belt-course bands, eave brackets) and `render.png` (north front)
  viewed against the photos.

## Identity / footprint

Identity confirmed: named candidate `d06e5a39-dd56-40cf-a6fe-037f888e90fc`
"Union Pacific Railroad Depot", 4.2 m from the NRHP point, 704.5 m2,
name-sim 1.00. The 70 x 9.5 m outline covers the whole depot + concourse +
Eating House including flared eaves, and its north-side notches track the
tower/bays. Walls are modelled inset from the eave outline, but the modelled
roof overhang (1.55 m each side over 8.2 m walls) makes the roof plane wider
than the 9.5 m outline, so the roof, not the walls, overshoots the footprint.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.0 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.4** |

Verdict: **HELD** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this HELD model still ships, honestly labelled).

## Largest discrepancy

Roof/massing dominance: in the render the four hip roofs merge into one huge,
low, unbroken dark plane that swallows the walls, tower and bays, where the
photos show distinct flared, bracketed eaves over a taller brick wall, a
tower that stands well clear of the ridge with a visible finial, and a tall
stepped Eating House gable. The tower and stepped gable are present but read
small; the concourse break between depot and Eating House barely reads.

## Fixes, in order

1. Break the roof plane up: differentiate the west extension (slightly lower
   hip), original depot, concourse and Eating House heights/pitches, flare
   the eaves with visible brackets, and pull the roof overhang back inside
   the 9.5 m footprint width.
2. Enlarge/raise the entrance tower (arch, three round-head windows, stone
   sill/bar, pyramid roof, finial) and the stepped kitchen gable with its
   round false window to photo prominence; strengthen the squared bays.
3. Open a readable concourse gap/arcade between depot and Eating House and
   check north/track-side door and transomed-sash rhythm against Section 7
   (baggage sliding door, telegraph bay dual gables, Eating House arch).

---

# Independent stage-5 re-judge — 93000883 Union Pacific Railroad Depot, Rawlins

Judge did not sculpt this model. Audit: `candidate.gltf` byte-identical to
`rounds/stage-5.gltf` (md5 `9eacaf9ded26414da0d0eb18cdce713e`, sha256
`830c266d2d39a3cbffd25ef657ad0823f8ef6124d0b4d38aa0a586774c8ea944`, 580524 bytes);
stage-3 retained distinct (sha256 `93d2b7f1…f18` as above).

## Evidence viewed
Nomination Section 7 continuation summary and photo sheet in Wyoming NPS
cache (`93000883-sheet.jpg`: NW front looking SW/SSE with stepped gable and
tower, main entrance arch/tower/squared bays, stepped-gable detail with
round false window, track side looking NE, east end/south side), `README.md`
stage-5 fix notes, `sculpt.py` `build(5)`, and stage-5 `render.png`
(oblique north front) compared with those photos. No new NPS fetch, no Overpass.

## Identity / footprint
Identity firm: named candidate `d06e5a39-dd56-40cf-a6fe-037f888e90fc`
"Union Pacific Railroad Depot", 4.2 m from NRHP point, 704.5 m2,
name-sim 1.00; 70x9.5 m outline is whole depot+concourse+Eating House incl.
flared eaves, north notches track tower/bays. Stage-5 overhang pulled to
0.65 m so roof width now equals footprint width; brackets inside footprint.

footprintProblem: `none`

## Scores
| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 4.0 |
| Materials/color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.70** |

Verdict: **PASS / publishable** (bar: mean >= 3.5, no category < 3,
footprint >= 3; all met). Under ship-everything it ships in any case;
this verdict additionally clears the quality bar.

## Largest discrepancy
Roof plane still dominates at render distance and flared/bracketed eave
detail reads small; tower finial is tiny and squared bays/concourse arcade,
though now readable, are simplified vs the photos' stone arch, sculpture
and transomed sash rhythm. Stepped gable with round false window and
enlarged tower now carry the identity.

## Regression check (stage 3 -> 5)
No regression: four ranges differentiated in eave/ridge height, concourse
recessed/lowered with arcade, tower raised (finial 11.4 m) clear of ridge,
stepped gable widened/raised (9.7 m), baggage sliding door and Eating House
arched entrance added, telegraph-bay dual gables kept, windows regular.
Stage-3 mean 3.40 -> stage-5 mean 3.70.
