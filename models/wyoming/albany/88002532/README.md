---
nrhp_ref: '88002532'
name: First National Bank of Rock River
state: wyoming
county: Albany
city: Rock River
address: 131 Ave. C
gers_id: e24d89bb-ceba-437d-9aba-0946c177911e
status: finished
held_reason: null
footprint_problem: too-big
footprint_evidence: wyoming-matches.json top candidate e24d89bb named exactly 'First
  National Bank of Rock River', point-in-footprint, 383.6 m2, score 115.0 (Overture
  2026-12-16.0, OpenStreetMap), identity firm; but outline ~9.5x40.6 m against documented
  24x130 ft (7.3x39.6 m), so model uses documented width aligned to east/Second St
  edge, excess left on blank west side. footprintProblem too-big (single value)
lon: -105.97861835
lat: 41.74345625
eave_height_m: 4.9
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88002532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88002532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88002532
sculpt: sculpt.py
anchor:
  lon: -105.97861835
  lat: 41.74345625
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json candidate 1)
  version: 1
  wkb: 010300000001000000050000004e2be0f9a07e5ac094bda59c2fdf44400cd759e3a27e5ac0e25aed612fdf44407d7b325aa27e5ac065c0fe9023df44401f060484a07e5ac0a0aa9dbc23df44404e2be0f9a07e5ac094bda59c2fdf4440
  bbox:
  - -105.9786919
  - 41.7432729
  - -105.9785471
  - 41.7436405
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88002532 - First National Bank of Rock River

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `rounds/stage-1..3.gltf` retained untouched, `candidate.gltf` equals stage 5, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch, no 429); Section 7 continuation read, photo sheet viewed. 1919 tall one-story brick bank, rectangular 24x130 ft, flat gravel/tar roof, stepped brick parapet with terra-cotta top course, molded terra-cotta cornice (egg-and-dart, dentils, FIRST NATIONAL BANK inscription), three-bay south facade with pedimented center entry on S-brackets, transom, flanking large fixed windows, concrete columns with composite capitals, stuccoed corner pilasters. East elevation modelled in documented south-to-north sequence (overhead garage door + transoms, 4-light windows, glass door, 36-light industrial sash, plate-glass doors, 24-light sash); beige stucco below intact top brick courses with corbelled band/segments (stage 3 trim). West elevation blank, north single metal door at west end, per Section 7. Stage 1 massing/parapet, stage 2 openings, stage 3 cornice/columns/pilasters/corbel work. Render SE view compared with nomination south+east photo; facade proportions and east sequence match, inscription lettering not modelled (band only).

## Footprint

wyoming-matches.json top candidate e24d89bb named exactly 'First National Bank of Rock River', point-in-footprint, 383.6 m2, score 115.0 (Overture 2026-12-16.0, OpenStreetMap), identity firm; but outline ~9.5x40.6 m against documented 24x130 ft (7.3x39.6 m), so model uses documented width aligned to east/Second St edge, excess left on blank west side. footprintProblem too-big (single value). Anchor is the footprint ring vertex-mean (sculpt origin), never the NRHP point; FOOTPRINTS/WKB embedded in `sculpt.py`.

## Stage 5 fix (HELD 3.30) — PENDING RE-JUDGE

Per JUDGE fixes: (1) materials separated — brick-red/terra-cotta accent
(intact east top courses, corbelled band/segments, coping) against beige
stucco (stucco texture carries WALL colour; glass moved to dark roof
mat, flat gravel/tar roof kept dark); (2) south facade legible — raised
block-letter FIRST NATIONAL BANK inscription (geometry, no texture),
dentil + egg-and-dart rows, larger concrete columns with capitals/bases
and a bolder entry pediment on S-bracket blocks; (3) east overhead door
rebuilt as a panelled pale metal garage door with panel seams, small
door lights and two-light transoms above, distinct from the industrial
sash; 36-light sash given 6x6 and 24-light 4x6 muntin grids, 4-light
windows crossed; (4) re-rendered SE (`render.png`) and checked south
facade + east elevation views against the nomination photos — inscription
reads correctly, east sequence/garage/sash read in order. West inset
from the too-big GERS outline is intentional and documented (documented
7.3 m width aligned to east/Second St edge, excess on blank west side);
FOOTPRINTS/anchor unchanged. `candidate.gltf` == `rounds/stage-5.gltf`;
stages 1-3 retained untouched. Status: **PENDING RE-JUDGE**, publishable
false. JUDGE.md not edited.

## Judge reviews

# JUDGE — 88002532 First National Bank of Rock River (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 text and Photos viewed from NPS cache
(`88002532-Text.pdf` / `88002532-Photos.pdf`, south facade,
south+east, south+west blank wall, east+north elevations),
`render.png`, README and `sculpt.py` inspected for hidden elevations.
No sculpt/README edits; only this JUDGE.md written. Pass bar:
mean >= 3.5, no category < 3, footprint fit >= 3. Ship-everything:
HELD = below bar / iterate, not withheld.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `e70c10674a14b13bc815db052bd830588b8fa4966cd5f9feae1eb69552a8f5ae`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 3.5 | 3.0 | 3.0 | 3.0 | 3.30 | **HELD** |

## Identity / footprintProblem

Identity firm: candidate `e24d89bb-ceba-437d-9aba-0946c177911e` named
exactly "First National Bank of Rock River", point-in-footprint,
383.6 m2, score 115.0 (Overture 2026-12-16.0, OpenStreetMap).
footprintProblem: `too-big` — outline ~9.5x40.6 m against the
documented 24x130 ft (7.3x39.6 m). The model correctly uses the
documented width aligned to the east/Second St edge, leaving the
~2.2 m excess on the blank west side, so length and street frontage
sit right but the west wall sits inset from its GERS outline.
Anchor ring-vertex-mean, unverified.

## Evidence summary

Section 7: 1919 tall one-story brick bank, rectangular 24x130 ft,
flat gravel/tar roof, stepped brick parapet with terra-cotta top
course, molded terra-cotta cornice (egg-and-dart, dentils,
"FIRST NATIONAL BANK" inscription), three-bay south facade with
pedimented centre entry on S-brackets, transom, flanking large
fixed windows, concrete columns with composite capitals, stuccoed
corner pilasters. East elevation in documented south-to-north
sequence (overhead garage door + transoms, 4-light windows, glass
door, 36-light industrial sash, plate-glass doors, 24-light sash);
beige stucco below intact top brick courses with corbelled
band/segments. West blank, north single metal door at west end.
Render (SE) shows the long low mass, three-bay facade and east
opening sequence in the right order.

## Largest remaining discrepancy

The identity facade is present but muted at render scale: the
inscription is a blank band (no lettering), egg-and-dart/dentils
are absent, the entry pediment and columns read small against the
photo's large concrete columns and pediment, and the east overhead
garage door renders as a dark multi-pane window grid rather than a
panelled metal door. Walls, cornice, pilasters and the intact east
brick top courses are one beige stucco tone, so the brick/terra-cotta
contrast that defines the parapet and east top band does not read.

## Specific fixes (next round, in order)

1. Separate materials: brick-red intact top courses/corbel work and
   terra-cotta cornice/coping against beige stucco; darker flat
   gravel/tar roof already reads, keep it.
2. Make the south facade legible: lettered inscription band (or
   raised block-letter suggestion), dentil course, larger columns
   with capitals and a bolder entry pediment on S-brackets.
3. Rebuild the east overhead door as a panelled metal garage door
   with its two-light transoms above, distinct from the industrial
   sash windows; check 36/24-light sash muntin density vs photos.
4. Re-render from the south facade and south+east photo viewpoints;
   confirm the west inset against the outline is intentional and
   documented, not drift.

## Re-judge stage5 (independent, 2026-12-31)

Candidate identity verified first: `candidate.gltf` == `rounds/stage-5.gltf`,
sha256 `8e212889378bcbeb91d80968ab9708407e8e97237615d9e30f4b895a72ad5a7b`
(stage-3 hash in the original judge above is superseded). Evidence:
stage-3 JUDGE/README nomination Section 7 + photo summary, stage-5
README fix record, `render.png` (SE) viewed, and `sculpt.py`/glTF audit
(bbox 7.85 x 6.02 x 40.84 m incl. parapet/trim; accent now brick-red
[0.63,0.35,0.24], glass on dark roof mat). No new NPS fetch; no Overpass.
Only this JUDGE.md appended.

Identity firm: GERS `e24d89bb-ceba-437d-9aba-0946c177911e` named exactly
"First National Bank of Rock River", point-in-footprint, 383.6 m2.
footprintProblem: `too-big` (single value) — outline ~9.5x40.6 m vs
documented 24x130 ft (7.3x39.6 m); model keeps documented width aligned
to the east/Second St edge, ~2.2 m excess left on the blank west side.

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 4.0 | 4.0 | 3.5 | 3.5 | 3.0 | 3.60 | **PASS** |

Bar: mean >= 3.5, no category < 3, footprint fit >= 3 — met.
Ship-everything: PASS is above bar; a HELD would still ship/iterate,
not be withheld.

Stage-5 fixes verified: brick-red/terra-cotta accent separates intact
east top courses, corbel band/segments and coping from beige stucco in
the render; raised block-letter FIRST NATIONAL BANK inscription,
dentil/egg-and-dart rows, larger columns (r=0.43) with capitals/bases
and bolder pediment on bracket blocks are in geometry (letter order
checked west-to-east as read from the south); east overhead door is now
a pale panelled metal door with seams, door lights and two-light
transoms, distinct from the 36-light 6x6 / 24-light 4x6 industrial sash
and crossed 4-light windows, in the documented south-to-north sequence.

Largest remaining discrepancy: at render scale the inscription and
dentils are present but barely legible, and the east brick top band
reads as one thick red stripe while the garage-door seams read red
rather than shadowed metal joints — material separation is now, if
anything, slightly over-stated against the stucco.

Regression check: no massing/opening regression vs stage 3 (same
documented plan, east sequence and west inset; stage-5 geometry is
additive over stage 3, with older columns/pediment buried inside the
larger replacements). Footprint/anchor unchanged.
