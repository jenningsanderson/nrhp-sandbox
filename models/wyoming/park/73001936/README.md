---
nrhp_ref: '73001936'
name: Irma Hotel
state: wyoming
county: Park
city: Cody
address: 1192 Sheridan Ave.
gers_id: c3c633ce-fea2-43be-a0da-e5135e22007f
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; merged L outline (original hotel + non-historic west annex);
  original block only modelled, footprint fit 2.5 gate despite mean 3.50
footprint_problem: too-big
footprint_evidence: wyoming-matches.json NRHP point (-109.05793, 44.52634) sits ~580
  m east of 1192 Sheridan Ave. and its candidates are other buildings; named 'The
  Irma Hotel' footprint found in local Overture extract overture-wy-00039.json at
  (-109.06448, 44.52578), consistent with published coordinates 44.52575,-109.06444,
  but its L outline (42.6x38.4 m) merges the original stone hotel with the west cream-brick
  annex (separate lot, explicitly not historic) and later additions
lon: -109.064476
lat: 44.5257766
eave_height_m: 7.6
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001936
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues; merged L outline (original hotel + non-historic west annex);
    original block only modelled, footprint fit 2.5 gate despite mean 3.50
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -109.064476
  lat: 44.5257766
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  version: 2
  wkb: 0103000000010000000700000091685dfe1e445bc0b3333b4151434640580c0d7a25445bc048c5ff1d51434640347b455c25445bc08921dedf454346401b1021ae1c445bc0180ad80e4643464098a432c51c445bc0fbeb70cf4e434640ea6ba7f71e445bc0d871b2c34e43464091685dfe1e445bc0b3333b4151434640
  bbox:
  - -109.0647874
  - 44.5255699
  - -109.0642505
  - 44.5259172
publishable: false
---

# 73001936 - Irma Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256 148ff6324af285abca7dfca22bc95fa76f6946e24572617ca56d7488372115af; `rounds/stage-1..3.gltf` preserved unchanged). Rendered with `pipeline/manual/render_fit.py` (`render.png` NE az -45 elev 14; `render-2.png` SW az 135 for the brick south/west elevations) and visually compared with the nomination NE-corner photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, PENDING-REJUDGE** (stage-3 judge mean 3.40), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1972 NE corner with veranda, balcony, lounge block and annex; c.1903 dining room and lobby interiors; historic NE-corner postcard). 1902 two-story hotel at Sheridan Ave./12th St. on a 100x150 ft lot, native stone front sides, common brick back/south/west, wide veranda along the east side with balcony above at the corner, true front a canted wall 10-12 ft long at the NE corner facing the intersection with triangular IRMA pediment, finials and flagpole, parapet/balustrade cornice, regular tall second-story windows, ground storefronts north, guest entrances west on Sheridan (bar/dining) and south on 12th. Early-1930s two-story cream-brick annex against the west side (14 rooms/floor) stands on a separate lot and is explicitly not part of the historic property; the one-story lounge in front of the north facade in 1972 is a later addition.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[73001936] point (-109.05793, 44.52634) is ~580 m east of the hotel; its top candidates (d1f71377, b55cdb91, 35f177e7) are buildings near that wrong point, not the Irma. Searching the local Overture extracts found exactly one named "The Irma Hotel" footprint, c3c633ce-fea2-43be-a0da-e5135e22007f v2 (OpenStreetMap + Microsoft ML Buildings, height 5.35 m), at (-109.06448, 44.52578) — 1192 Sheridan Ave., consistent with published coordinates 44.52575,-109.06444. Identity is firm by name/address, but the L outline (42.6x38.4 m) merges original + west annex + later additions, hence footprintProblem: `too-big` (single value). The model subdivides the outline and sculpts only the original stone block in its east/central portion (east wall inset so the veranda reaches the footprint east edge, canted NE corner at the notch); annex and lounge are unmodelled. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story stone block with canted NE corner, flat roof, parapet, east veranda deck/roof and corner balcony wrap. 2 Openings/features: nine east and six north second-story windows, east ground doors/windows, north storefronts and west entrance, canted corner entrance and wide window, south/west windows, veranda columns, balcony railings, steps. 3 Materials: parapet cap, cornice/string-course/base bands, sills, IRMA pediment with finials and flagpole, balcony edge trim. Render (NE) viewed and iterated once (corner veranda deck added so balcony columns land): veranda rhythm, canted front, pediment and parapet read against the nomination photos; ashlar texture carries the stone colour.

## Palette / heights

Buff native stone (ashlar texture), dark flat roof, light trim, dark sash. Heights photo-estimated: eave 7.6 m, parapet cap 8.55 m, pediment 10.22 m (stage 5), flagpole 11.2 m (Overture height 5.35 m reads low for two stories plus parapet).

## Stage 5 fix round (pending-rejudge)

Judge stage 3: mean 3.40 HELD (4.0/3.5/3.5/3.5, footprint fit 2.5);
largest discrepancy = merged outline leaving the western strip empty
(correct modelling choice, caps footprint fit). Per judge instruction the
hotel was NOT stretched and the annex NOT modelled to fill the L;
footprintProblem stays `too-big` (single value), subdivision line still
inferred, not surveyed. Fixes: (1) taller clearly triangular mock-gable
pediment (apex 10.22 m, proud of the cant plane, accent edge beams) with
raised THE IRMA lettering as hand-specified stroke geometry — nomination:
title "spelled out in large, raised lettering" beneath its
"shelter­ing-mock-gable", sculpted buffalo head below it (modelled as
ringed disc + horns over the corner window); larger finials (block +
collar + cone to 10.12 m), flagpole to 11.2 m. (2) Corner window broken
into three sash windows. (3) Common-brick differentiation: south/west
brick-tone panels with pale mortar courses (roof material warmed to
double as brick tone — only four materials exist), buff ashlar kept on
north/east/cant. Renders viewed NE + SW: THE IRMA pediment, finials and
triple sash read at the corner; SW view shows brick south/west against
stone parapet/cornice.

## Gaps / unmodelled complex members

West cream-brick annex and one-story lounge addition unmodelled (non-historic/later, flagged above); exact subdivision line between original block and annex inside the merged outline is inferred, not surveyed; other signs, cherrywood bar and interiors out of scope; west elevation undocumented (annex-covered) beyond brick material; ground-floor cobblestone-vs-sandrock split on the front sides not differentiated. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge review — 73001936 Irma Hotel

Independent judge: a separate agent who did not sculpt this model.
Judged critically against the nomination evidence recorded in README.md
(Section 7 + photos, NPS links therein), sculpt.py, and render.png (NE view).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing another fix
round, not withheld from shipping.
Verified: candidate.gltf == rounds/stage-3.gltf (cmp identical,
md5 b02cab66b4f4a8c4e5596bf5caefaf1f).

## Evidence / identity

Evidence: 1902 two-story hotel, native stone front sides / common brick
back, wide east veranda with corner balcony above, canted NE-corner front
(10–12 ft) with triangular IRMA pediment, finials and flagpole,
parapet/balustrade cornice, regular tall second-story windows, north
storefronts. Early-1930s west cream-brick annex is on a separate lot and
explicitly not historic; one-story north lounge is a later addition.

Identity: FIRM by name/address — the single named "The Irma Hotel"
Overture footprint c3c633ce-fea2-43be-a0da-e5135e22007f at
(-109.06448, 44.52578), 1192 Sheridan Ave., consistent with published
coordinates; the NRHP point ~580 m east is a wrong/locale point and its
candidates are other buildings. Anchor is the footprint ring vertex-mean,
unverified.

footprintProblem: `too-big` (single value) — the 42.6x38.4 m L outline
merges the original stone hotel with the non-historic west annex and
later additions. The model correctly subdivides it and sculpts only the
original block (veranda to the east edge, canted corner at the notch),
leaving the annex/lounge unmodelled; the subdivision line is inferred,
not surveyed.

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.40** |

**Verdict: HELD** (mean < 3.5 and footprint fit < 3; ships anyway under
ship-everything, with this verdict recorded honestly).

The building itself reads well in the NE render: two-story parapeted
stone block, canted corner front, full east veranda/balcony rhythm with
columns and railings, regular tall upper windows and north storefronts.
Deductions: the IRMA pediment is a low, barely triangular cap with no
lettering and undersized finials, so the signature corner reads weaker
than the nomination photos; the canted-corner window is one oversize
four-pane slab; all elevations carry the same buff ashlar, so the
documented common-brick back/south/west is not differentiated.

## Largest remaining discrepancy

Footprint fit: because the matched outline merges original + annex +
additions, the (correctly historic-only) model occupies only the
east/central portion of its footprint — roughly a 24x31 m model inside a
42.6x38.4 m L — so on the map a large western strip of the matched
footprint is empty and the original/annex subdivision line is inferred.
That is the right modelling choice for the listed resource, but it does
not root/fill the footprint it is matched to, and it caps this round
below the bar however good the hotel itself is.

## Specific fixes for next round

1. Footprint: seek a split/corrected footprint for the original block in
   the latest Overture release, or verify the subdivision line against
   parcel/photo evidence and record it explicitly; do not stretch the
   hotel or model the non-historic annex to fill the L.
2. Strengthen the canted-corner pediment: taller, clearly triangular,
   with IRMA lettering (or an explicit no-lettering note), larger
   finials, and a flagpole that reads at map scale.
3. Break the corner window into the documented sash pattern; check
   east/north bay counts and storefront divisions against the photos.
4. Differentiate materials: buff ashlar stone on front sides, common
   brick tone on back/south/west walls.
5. Re-render NE plus a west/south view so the annex-side wall and brick
   elevations can be judged, not only the documented corner.

Judge did not edit sculpt.py or README.md; only this JUDGE.md was created.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this
model. Verified `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`148ff6324af285abca7dfca22bc95fa76f6946e24572617ca56d7488372115af`).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD still ships, recorded honestly.

Evidence actually read/seen: README.md and sculpt.py (header, stage-5
extras), nomination text extract and photos in the Wyoming NPS cache
(1972 NE-corner exterior `73001936-ph-01.png`, interior views), and both
renders viewed (`render.png` NE, `render-2.png` SW, plus a NE crop).
Nomination: 1902 two-story hotel, native-stone front sides, common-brick
back/south/west, wide east veranda with corner balcony, canted NE-corner
front (10–12 ft) with triangular IRMA pediment, finials and flagpole,
parapet/balustrade cornice, regular tall second-story windows, north
storefronts; early-1930s west cream-brick annex on a separate lot is
explicitly not historic, one-story north lounge is a later addition.

Identity: FIRM by name/address — the single named "The Irma Hotel"
footprint `c3c633ce-fea2-43be-a0da-e5135e22007f` at 1192 Sheridan Ave.;
the NRHP point ~580 m east is a wrong/locale point. Anchor is the
footprint ring vertex-mean, unverified.

footprintProblem: `too-big` (single value) — the 42.6x38.4 m L outline
still merges the original stone hotel with the non-historic west annex
and later additions. The model correctly sculpts only the original block
and leaves annex/lounge unmodelled; the subdivision line remains
inferred, not surveyed. A merged-footprint model is not passed on
appearance alone.

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 4.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.5 |
| **Mean** | **3.50** |

**Verdict: HELD** (mean meets 3.5 and no category is below 3 except
footprint fit 2.5 < 3; ships anyway under ship-everything). The NE crop
now reads clearly: taller triangular pediment with raised IRMA lettering
(THE small above it), larger finials, flagpole, buffalo medallion, and
the corner window broken into three sash windows over the canted corner,
with the east veranda/balcony rhythm and regular upper windows intact.
The SW render differentiates dark common-brick south/west walls from the
buff stone front, though the pale mortar courses read as strong
horizontal stripes and the brick tone merges with the flat roof colour.

### Largest remaining discrepancy

Unchanged from stage 3: footprint fit. The (correctly historic-only)
~24x31 m model occupies only the east/central portion of its matched
42.6x38.4 m merged L, leaving a large western strip of the footprint
empty on the map, with an inferred original/annex subdivision line.
Stretching the hotel or modelling the non-historic annex to fill the L
would be wrong; only a split/corrected footprint for the original block
(or a surveyed subdivision) can lift this above the bar.

Regression check vs stage 3 (4.0/3.5/3.5/3.5/2.5, mean 3.40): features
3.5 -> 4.0 (pediment/lettering/finials/flagpole, triple sash); massing,
openings, materials and footprint fit unchanged in score — materials
differentiation is real but stripe-crude, so no materials gain. No
regression in massing, veranda, bay rhythm or corner geometry; mean
3.40 -> 3.50, verdict remains HELD on footprint fit alone.
