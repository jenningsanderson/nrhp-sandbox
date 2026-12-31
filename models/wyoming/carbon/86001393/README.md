---
nrhp_ref: '86001393'
name: Stockgrowers Bank
state: wyoming
county: Carbon
city: Dixon
address: Third Street
gers_id: 4c78f92b-aedd-4235-b1f8-144f136bc41f
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: reassigned named candidate 4c78f92b 'Dixon Town Hall' (nomination
  common name, 15.9 m from NRHP point, 123.6 m2, canted SE corner in outline matching
  Section 7 canted facade); top candidate 8f04906e unnamed rectangle rejected
lon: -107.5357861
lat: 41.0345855
eave_height_m: 4.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001393.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001393.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001393
sculpt: sculpt.py
anchor:
  lon: -107.5357861
  lat: 41.0345855
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 01030000000100000006000000a57334fd48e25ac0f18c6c9d6e84444080d6fcf84be25ac07a14538e6e844440a96cb30c4ce25ac0404a91216c844440636a019049e25ac0404a91216c844440d50eda0649e25ac03354200e6d844440a57334fd48e25ac0f18c6c9d6e844440
  bbox:
  - -107.5358917
  - 41.0345499
  - -107.5357049
  - 41.0346257
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001393 - Stockgrowers Bank

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, cmp-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (south side looking north, rear and south facade looking NE, east display front). Single-story 1916 ornamented rock-faced concrete-block bank on a concrete foundation with basement, canted entrance facade with sidelight-transomed door, four fixed display windows with transoms dominating the front, fabricated tin cornice with egg-and-dart and floral ornament, asphalt flat roof, safe room inside (not modelled). Common name Dixon Town Hall (town hall since 1975).

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[86001393] top candidate 8f04906e (unnamed, 68.3 m2, 14.8 m, plain rectangle) rejected: candidate 4c78f92b-aedd-4235-b1f8-144f136bc41f v1 is named "Dixon Town Hall" -- the nomination's common name -- at 15.9 m, 123.6 m2, and its outline carries the canted south-east corner the text and photos describe (15.7x8.4 m envelope). Identity firm by name plus cant. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: canted-corner block, flat asphalt roof, tin cornice parapet. 2 Openings: south door/sash/display window, two east display windows, canted sidelight door with steps, plain north/west windows. 3 Materials: display transom bars, watertable band, cornice dentil brackets, chimney. Render (SE, south + east fronts) viewed against photos: cant, display glazing and cornice read; stone texture carries the grey-tan concrete-block colour.

## Palette / heights

Grey-tan rock-faced concrete block (stone texture), dark asphalt roof, pale tin cornice/trim, dark glazing. Heights estimated from photos: eave 4.6 m, cornice parapet 5.2 m.

## Gaps / unmodelled complex members

Single-building listing. Egg-and-dart/floral cornice ornament abstracted as dentils; safe room/interior not modelled. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Independent stage-3 judge — 86001393 Stockgrowers Bank, Dixon

Judge did not sculpt this model. `candidate.gltf` verified byte-identical to
`rounds/stage-3.gltf` (md5 `13aa226f8419fc996ffe34cf8bf0f6f8`; sha256
`665a7d0640756e52ade1f1ba000ea15acdd1238583a5ebe0d6c3743fe8e4087d`).

## Evidence viewed

- Nomination Section 7 in cache
  `~/workspace/goals/national-nrhp-buildings-map/hidden_files/wyoming-2026-12-30/nps-cache/86001393.txt`
  (Text/Photos PDFs alongside): single-story 1916 canted-facade rectangular
  bank (common name Dixon Town Hall), ornamented rock-faced concrete block,
  concrete foundation/basement, four fixed display windows with transoms
  dominating the front, canted entrance with sidelight-transomed door,
  fabricated tin cornice with egg-and-dart/floral ornament, asphalt flat roof.
- Nomination photos `86001393-sheet.jpg` (east display front with two large
  transomed displays; rear/south looking NE; south side looking north with
  door, two sash and one display): light rock-faced block, plain projecting
  tin cornice, raised main floor with steps, small roof chimney.
- `README.md`, `sculpt.py` (canted-corner plan approx. 15.5 x 8.4 m, eave
  4.6 m, cornice parapet 5.2 m, south door/sash/display, two east displays,
  canted sidelight door, transom bars, watertable, cornice dentils, chimney)
  and `render.png` (SE, south + east fronts) viewed against the photos.

## Identity / footprint

Identity confirmed: reassigned candidate `4c78f92b-aedd-4235-b1f8-144f136bc41f`
is named "Dixon Town Hall" — the nomination's common name — 15.9 m from the
NRHP point, 123.6 m2, and its outline carries the canted SE corner described
in Section 7 and visible in the photos; the unnamed rectangular top candidate
was rightly rejected. Plan, cant and display-front orientation all track.

footprintProblem: `none`

## Scores

| Category | Score |
|---|---:|
| Massing/roof | 3.5 |
| Openings/bays | 3.5 |
| Features | 3.5 |
| Materials/color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PUBLISHABLE** (bar: mean >= 3.5, no category < 3, footprint >= 3;
under ship-everything this model ships either way, honestly labelled).

## Largest discrepancy

Materials/cornice reading: the render's walls are a dark grey-brown where the
photos show light rock-faced block, and the abstracted dentil brackets read
as a heavy, regularly toothed band under a thick parapet, where the real tin
cornice is a plainer projecting cap with fine egg-and-dart/floral ornament.
Display glazing is also subdivided into a regular grid, where the photos show
large fixed panes with only a small-paned transom strip at the top.

## Fixes, in order

1. Lighten the wall palette toward the pale rock-faced block in the photos
   and thin the cornice/parapet; make the dentils finer and shallower so the
   tin cornice reads as ornament, not structure.
2. Rework display windows as large fixed panes with a distinct small-paned
   transom band only, matching the east-front photo.
3. Raise the watertable/foundation expression slightly and keep the raised
   floor/steps relationship seen on the south side.
