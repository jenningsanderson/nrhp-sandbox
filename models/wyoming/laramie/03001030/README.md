---
nrhp_ref: '03001030'
name: Continental Oil Company
state: wyoming
county: Laramie
city: Cheyenne
address: 801 W. 19th St.
gers_id: e7f7fdbf-56ba-48de-bb81-425f026b8b84
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-second-building
footprint_evidence: Building 1 candidate e7f7fdbf v2 named Continental Oil Company,
  269.8 m2, height 5.17 m, uv 15.1x18.7 m (main 40x60 ft + dock/rear addition); garage
  within candidate 6005801e v4, 167.4 m2, 15.0x11.1 m immediately south (merged garage/south-addition/metal
  building), modelled at documented 35x26 ft in its western part
lon: -104.8238611
lat: 41.1326507
eave_height_m: 5.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001030
sculpt: sculpt.py
anchor:
  lon: -104.8238611
  lat: 41.1326507
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000fabfd99cb9345ac0e939330bfe9044404cfa7b29bc345ac01a96f551fc90444089d349b6ba345ac0abd84e4af79044404ec46c13b8345ac0bc6b1a25f9904440fabfd99cb9345ac0e939330bfe904440
  bbox:
  - -104.8239845
  - 41.1325467
  - -104.8237351
  - 41.1327528
publishable: false
gers_ids:
- e7f7fdbf-56ba-48de-bb81-425f026b8b84
- 6005801e-4d61-42d5-8185-52f54c777759
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001030 - Continental Oil Company

Bespoke `sculpt.py` (no arguments; writes `rounds/stage-1..2.gltf` and `candidate.gltf` == `rounds/stage-3.gltf`, sha256-verified). NPS Text+Photos fetched paced (no 429) to shared Wyoming cache 2026-12-31; Section 7 read, photos viewed. Rendered `render.png` with `pipeline/manual/render_fit.py` and visually compared. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE untouched (coordinator's). Status **PENDING-JUDGE**, publishable false.

## Evidence (Section 7 read; photos viewed)
Two contributing buildings. Building 1: one-story shed-roofed face-brick warehouse 40x60 ft, ashlar foundation, corbeled/dentil cornice + parapet east/north, three-stepped south parapet, segmented-arch east openings/boarded loading bay, north 1/1 windows + covered entrance (sign abstracted), west arched loading bay/high windows/wood dock, 1923 metal-sided rear addition, NW vestibule, half-height south brick addition. Building 2: brick garage 35x26x10 ft, three north twin-leaf bays, pilasters with contrasting patterns, indented cornice/soldier course, stepped side parapets, hopper windows (not in nomination photos; from Section 7). Building 3 metal (noncontributing) unmodelled. Photos: NW/NE, SW.
## Stages
1 Both buildings + additions/dock/vestibule/stepped parapets. 2 Arched/rectangular openings, garage bays, hopper windows, steps. 3 Dentil cornice, stone lintels, ashlar band, garage pilasters/soldier course, dock rail. Renders NE (photo viewpoint) and SW viewed: arched bay, rear addition and garage massing read; brick texture carries colour.
## Gaps
Garage exact position within merged second footprint uncertain (western part assumed, flagged); diagonal door paneling and sign lettering abstracted. No Mapillary needed.

## Stage 5 fix (2026-12-31, judge HELD 2.7, footprintProblem wrong-shape)
Addressed judge fix list: Building 1 (and garage) brick lightened to the whitewashed/mottled tone in the nomination photos, ashlar foundation band kept distinct; west arched loading bay rebuilt as dark twin-leaf doors with centre seam and panel rails under a dark arched head; high west windows widened to the broad segmental panels photographed, with segmental lintels/sills; garage twin-leaf seams added. South/elevated render (`render-south.png`) added showing the garage, plus west `render.png`, both viewed against photos. `wrong-shape` flag stands until the merged second footprint is split or garage position confirmed. `candidate.gltf` == `rounds/stage-5.gltf` (sha256-verified, clean rerun). Pending re-judge; JUDGE.md/index untouched.

## Judge reviews

# Judge review — 03001030 Continental Oil Company

Independent stage-3 judge (did not sculpt this model), 2026-12-31.
Evidence re-read/seen by judge: NPS nomination Text Section 7 and Photos
(NE/NW Building 1, SW/west side; Building 2 garage not photographed),
fetched paced (no 429, no Overpass), plus `render.png` and
README/sculpt.py. Identity: Continental Oil Company, 801 W. 19th St.,
Cheyenne; Building 1 GERS `e7f7fdbf-56ba-48de-bb81-425f026b8b84`
(named Continental Oil Company), garage within second footprint
`6005801e-4d61-42d5-8185-52f54c777759`. Candidate identity verified:
`candidate.gltf` == `rounds/stage-3.gltf`, sha256
`5da2a1f9752d46a9ebe9cbed9352626122c42cfd520ef5d45ea982dac06f37b1`.

footprintProblem: `wrong-shape` — Building 1's footprint fits the
documented 40x60 ft warehouse plus dock/rear addition, but the
contributing 35x26 ft garage sits inside a merged second footprint
(garage + south addition/metal building, 15.0x11.1 m) and is modelled
at documented size in its assumed western part. Garage placement
within that polygon is uncertain, so footprint fit is demoted below
the bar; the noncontributing metal Building 3 is correctly unmodelled.

Scores: massing/roof 3.0, openings/bays 3.0, features 3.0,
materials/color 2.5, footprint fit 2.0 (mean 2.7)

What reads correctly: one-story shed-roofed Building 1 with parapet,
corbeled/dentil cornice, ashlar foundation band, segmented-arch east
openings, north 1/1 windows and pale Conoco signboard panel, west
arched loading bay, metal-sided rear addition, NW vestibule, and
half-height south addition; garage present in geometry at documented
35x26 ft with three north twin-leaf bays, pilasters, soldier course,
stepped side parapets, and hopper windows per Section 7 (garage is
behind Building 1 in the supplied render, so it was verified in
sculpt.py/geometry, not visually). No invented complexity; window
regularity preserved.

**Largest discrepancy:** materials/color — in the nomination photos
Building 1 is light, whitewashed/mottled face brick, but the model is
uniform dark red-brown, so it reads as a different, heavier building.
Compounding it, the west arched loading bay renders as a pale infill
arch whereas the SW photo shows a dark open twin-leaf bay, and the
high west windows are wide dark segmental panels in the photo but
small arched windows in the model.

Fixes for next round (stage 4/5, in priority order):
1. Lighten Building 1 (and garage) brick toward the whitewashed/
   mottled tone in the photos; keep ashlar band distinct.
2. Make the west arched bay dark twin-leaf doors, and widen the high
   west windows to the segmental panels photographed.
3. Render a south/elevated view showing the garage for visual
   verification, and keep the `wrong-shape` flag until the merged
   second footprint is split or the garage position is confirmed.

Verdict: **HELD-QUALITY (shipped, noted)** — pass bar mean ≥3.5, no
category <3, footprint fit ≥3; materials/color 2.5, footprint fit 2.0
(`wrong-shape`), and mean 2.7 miss the bar. Ship-everything: shipped
with quality and footprint problem noted, not held back.

## Independent stage-5 re-judge (2026-12-31, did not sculpt/fix)
Candidate verified `candidate.gltf` == `rounds/stage-5.gltf`, sha256 `e1787656781e012a0d328b8af77faf6187f8f09f58d79929db2e8314ff8f7d57`. Renders (west + south) vs cached NPS photos/text re-checked.
Scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.0, footprint fit 2.0 (mean 2.9). footprintProblem `wrong-shape` stands.
Verdict: **HELD** (mean <3.5, footprint fit <3; shipped, noted).
Largest discrepancy: garage in south render reads as a plain oversized block with its three north bays/pilasters unverifiable and placement within merged footprint still uncertain; brick lightening overshot to uniform tan, losing whitewashed/mottled brick and ashlar distinction. Dark twin-leaf west arch now correct.
Regression: materials overshoot only; openings regular, no added complexity.
