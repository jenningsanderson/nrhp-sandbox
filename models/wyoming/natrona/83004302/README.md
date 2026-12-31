---
nrhp_ref: '83004302'
name: Midwest Oil Company Hotel
state: wyoming
county: Natrona
city: Casper
address: 136 E. 6th St.
gers_id: 165b0c7c-ed26-4e23-95ae-49e041b118bc
status: finished
footprint_problem: none
lon: -106.32413865000001
lat: 42.84477985
eave_height_m: 7.7
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004302
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.32413865000001
  lat: 42.84477985
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000e1157772bc945ac06b2112cf236c45406e799bedc0945ac06b2112cf236c45406e799bedc0945ac073f0f1ae1f6c4540e1157772bc945ac073f0f1ae1f6c4540e1157772bc945ac06b2112cf236c4540
  bbox:
  - -106.32428741455078
  - 42.8447151184082
  - -106.32398986816406
  - 42.8448486328125
publishable: true
held_reason: null
---

# 83004302 - Midwest Oil Company Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; candidate = stage 3, hash-verified). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/manual/render_fit.py` (`render.png`, NE view) and visually compared
with the nomination photos; roof pitch raised after first render read flat.
No generic generator, no photo textures, no Mapillary needed. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Early-1920s (Garbutt & Weidner), 2-story red-brick rectangular hotel /
Casper Women's Clubhouse on full/raised basement, hipped tile roof, boxed
cornice with heavy brackets under eaves, regular double-hung fenestration
(1st story 1/16 lights, 2nd 8/1), decorative terra-cotta floral-rosette trim
around each window, elegant entry with terra-cotta pilasters, egg-and-dart
molding and mock pediment, single wood door with beveled glass, two smaller
semicircular windows flanking the door, three larger semicircular windows
with terra-cotta flower boxes above the entry. Photos viewed: front
(3 rect + 3 arch + 3 rect upper bays), southeast, northeast (3-bay sides),
entry detail (lanterns, planters, 136 door).

## Match decision / footprintProblem evidence

Top candidate accepted: `165b0c7c-ed26-4e23-95ae-49e041b118bc`, Overture-named
'Midwest Oil Company Hotel' (name-sim 1.00), point-in-footprint, score 115,
22.3 x 14.0 m, Overture height 8.21 m. footprintProblem: none. Front modelled
on the north (6th St) face. Anchor is the footprint ring vertex-mean,
unverified; never the NRHP point.

## Stages

1. Massing: raised-basement 2-story brick block, low hipped tile roof, chimney.
2. Openings/features: front 9-bay rhythm with 3 arched centre windows, small
   arched sidelights, central door + steps, 3-bay sides, regular rear windows
   + service door (generic, undocumented), basement windows.
3. Materials/refinement: light basement + water table, boxed cornice with
   brackets, terra-cotta entry pilasters/entablature/mock pediment, lanterns,
   planters, flower boxes, window-head trim, corner strips.

## Palette / heights

Red brick, terra-cotta/light trim, tile roof, dark glazing. Eave 7.7 m,
ridge 10.3 m — photo-estimated (2 stories + raised basement; Overture height
8.21 m sits between eave and ridge). Render wall colour reads pale from
texture averaging; coded wall colour is red brick.

## Gaps

Rear elevation generic (not photographed); interior oak/pine/fir woodwork,
staircase, plaster frieze not modelled; terra-cotta rosette/egg-and-dart
detail as trim ticks, not carved ornament.

## Judge reviews

# Judge review — 83004302 Midwest Oil Company Hotel

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically against
nomination Section 7 + photos, `sculpt.py`, `render.png`, and `rounds/`.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD would mean below the bar and needing another
fix round, not withheld.

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.5 |
| **Mean** | **3.80** |

Verdict: PASS — pass-bar assessment: mean 3.80 >= 3.5, no category < 3,
footprint fit 4.5 >= 3.

## Evidence checked

Nomination Section 7 read and all four photos viewed (front, southeast,
northeast, entry detail): early-1920s 2-story red-brick rectangular
hotel/clubhouse on a full/raised basement, hipped tile roof, boxed cornice
with heavy brackets under broad eaves, regular double-hung fenestration
(1st story 1/16 lights, 2nd 8/1), decorative terra-cotta floral-rosette trim
around each window, terra-cotta entry pilasters with egg-and-dart molding and
mock pediment, single wood door with beveled glass, two smaller semicircular
windows flanking the door, three larger semicircular windows with terra-cotta
flower boxes above the entry. Front photo: 3 rectangular + 3 arched + 3
rectangular upper bays; side photos: 3 bays per side, both floors. The model
reproduces that bay rhythm, the arched centre group, small arched sidelights,
central door/steps, basement windows, light basement/water table, cornice
brackets, entry pilasters/entablature, lanterns, planters and flower boxes.

## Identity check

Confident identity, not assumptive/provisional: top candidate
`165b0c7c-ed26-4e23-95ae-49e041b118bc` is Overture-named 'Midwest Oil Company
Hotel' (exact name), point-in-footprint, 22.3 x 14.0 m rectangle matching the
model walls exactly. I decoded the footprint WKB independently: a clean
axis-aligned rectangle, and the anchor is its centre (inside the footprint,
never the NRHP point), though the README still flags it unverified.
footprintProblem: none (single value).

## Largest discrepancy

Window surrounds: the photos show broad light terra-cotta surrounds framing
every window, which is much of the building's identity, but the model has only
thin head ticks on the front and none on the sides, so the tall dark sash read
plainer and narrower than the real openings. Secondary: the chimney is a tall
dark (accent-material) block rising well above the ridge, where the photos
show a low brick chimney; the stage-3 corner terra-cotta strips on the front
are not in the photos (corners are plain brick); brackets are modelled only on
front/rear, not the sides; rear elevation is generic/undocumented (labelled
as such). The pale wall wash in `render.png` is a texture/render artifact, not
geometry: coded wall colour is red brick [0.52, 0.28, 0.22] with brick
texture, tile roof [0.45, 0.25, 0.18], terra-cotta trim — scored as coded.

## Regression / detail check

Stage 1 -> 2 -> 3 compared via `rounds/` and `render.png`. Candidate verified
identical to stage 3: md5 `7054ebf5600499b221ce42fae2fa3b0a` for both
`candidate.gltf` and `rounds/stage-3.gltf`. Stage 1 massing (raised-basement
block, low hipped roof, eave 7.7 m / ridge 10.3 m) is preserved; stage 2 adds
the documented openings with regular rectangular sash staying regular (no
panelization shards in the render); stage 3 adds basement/cornice/entry
refinement without silhouette regression. Silhouette details checked against
Section 7/photos: hipped (not gabled) tile roof correct, no invented dormers
or finials, arched centre windows are arches not rectangles; the oversized
dark chimney and invented corner strips above are the only silhouette/detail
overstatements, counted under Features/Materials rather than as a regression.

## Specific fixes for next round

1. Give every front and side window a full light terra-cotta surround (jambs
   + sill, not just a head tick) so openings read at photo width.
2. Shrink the chimney to the low brick stack in the photos and give it the
   wall/brick material, not dark accent.
3. Remove the invented front corner terra-cotta strips; add cornice brackets
   to the side elevations to match the northeast/southeast photos.
4. Keep the rear labelled generic/undocumented; do not add detail there
   without evidence.

Judge touched only this JUDGE.md; did not edit sculpt.py or README.md.
