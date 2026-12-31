---
nrhp_ref: '86002321'
name: Ainsworth House
state: wyoming
county: Washakie
city: Big Trails
address: Spring Creek Rd.
gers_id: 86176a84-dd3c-41cc-8c6e-64c6b07b2a4b
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; footprint covers log house only; 1886 frame portion absent
  from Overture, not modelled, survival unverified
lon: -107.3137472
lat: 43.7968518
eave_height_m: 2.7
total_height_m: 4.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002321.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002321.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002321
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; footprint covers log house only; 1886 frame portion absent
    from Overture, not modelled, survival unverified
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.3137472
  lat: 43.7968518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000a88aa9f413d45ac0aed9ca4bfee54540a88aa9f413d45ac047acc5a700e64540ddb1d82615d45ac047acc5a700e64540ddb1d82615d45ac0aed9ca4bfee54540a88aa9f413d45ac0aed9ca4bfee54540
  bbox:
  - -107.313791
  - 43.796823
  - -107.313718
  - 43.796895
publishable: false
---

# 86002321 - Ainsworth House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE** (sculptor did not
judge this model). Nomination Text+Photos PDFs digitized and read/viewed
(cache-first, NPS pdfhost); Mapillary not needed (restricted working ranch,
NPS photos sufficient).

## Evidence (nomination Section 7 + continuation sheets read; Photos 1-10 viewed)

- Two separate but abutting buildings on the west bank of Crooked Creek among
  cottonwoods, ~300 m south of the modern Greet Ranch buildings, NE 1/4
  Sec. 8 T44N R87W, ~2 mi north of Big Trails via Spring Creek Road; original
  site, good condition, altered, unoccupied/storage use in 1985.
- 1886 frame house: single-storey, rough-sawn horizontal boards over wood
  frame, gabled planed-board roof "seriously deteriorated" by 1985, later
  square-hewn-log-and-dirt insulation cladding, front/rear doors, single
  window, third doorway in its southern wall into the log house.
- Log house abutting the frame house's southern elevation: substantial
  1.5-storey dovetailed notched-log house, first storey 1890 (two rooms,
  sill-log foundation, hewn logs chinked with poles/gypsum east, mud west,
  gun portal in the northwestern corner), half-storey raised with clapboards
  in 1911; eastern-room windows expanded to doorways, western-room window
  likewise expanded; southern elevation has a second-storey doorway (for a
  future addition); metal-clad gabled roof with two gabled dormers with fixed
  windows.
- Photos (1985): log house long east/west eave facades with expanded
  doorways and one dormer per slope, south gable with boarded upper door +
  window and low cellar openings, lower frame building abutting to the north
  under cottonwoods.

## Match decision

Explicit reassignment to the sole candidate `86176a84-dd3c-41cc-8c6e-64c6b07b2a4b`
(version 4, 47.0 m2, 5.9 x 8.0 m, Overture height 4.51 m), despite score 0.0 /
113.3 m in the match file: that distance is from the centroid of a
circumscribed NRHP boundary polygon, not a building point, and the polygon
itself sits west of the candidate. Convergence: (1) candidate centroid
(-107.313755, 43.796859) is ~2 m from the published NRHP coordinates
43.796858, -107.313731; (2) it is the only Overture building within 300 m,
with the next buildings 318 m+ north — the modern Greet Ranch cluster,
exactly Section 7's "approximately 300 meters south of the modern buildings";
(3) size and 4.51 m height fit the 1.5-storey log house. **Footprint-fit
evidence for coordinator (footprintProblem): footprint covers the log house
only; the 1886 frame portion abutting north is absent from Overture
(deteriorated roof/tree cover in 1985; current survival unverified) and is
flagged, not modelled — complexes model the matched building only.** Anchor
unverified.

## Stages

1. Massing: 1.5-storey log house in the footprint rect (5.9 x 8.0 m), ridge
   N-S, metal gable roof, eave 2.9 m / ridge 4.55 m.
2. Openings/features: two expanded east doorways, expanded west doorway +
   window, NW gun portal slit, boarded south-gable upper door + window, low
   south cellar openings, north doorway into the frame house + gable window,
   gabled dormers on both roof slopes (offset, as photographed).
3. Materials/refinement: sill-log foundation band, 1911 clapboard
   half-storey band under the eaves, dovetail corner posts; hewn-log brown
   walls with horizontal-course texture, grey metal roof. Candidate =
   stage 3, PENDING-JUDGE.

## Palette / heights

Weathered hewn-log brown, pale clapboard band/trim, grey standing metal roof,
dark openings. Eave 2.9 m, ridge 4.55 m (Overture height 4.51 m).

## Gaps

- 1886 frame house (north) not in footprint and not modelled; whether it
  survives is unverified (roof seriously deteriorated in 1985).
- Footprint is a clean ML rectangle; log-house plan dimensions beyond it are
  not surveyed, and dormer offsets/opening positions are from photos.
- No chimney is described or clearly photographed; none modelled.

## Stage 5 fix round (2026-12-30, pending-rejudge)

Judge (stage 3): mean 2.5 HELD (Massing/Openings/Features 2.5,
Materials 2.0, Footprint 3.0); largest discrepancy roof/massing
proportions + invented pale trim, with panelization bowties.
Fixes: eave 2.9->2.7 m, ridge 4.55->4.25 m (shallower gable per
1985 photos); dormers shrunk (1.05x1.0 -> 0.8x0.75 m), seated lower
and offset toward the south end as photographed (photos 5/7);
continuous pale eave band and cream corner posts removed --
1911 clapboard half-storey now a proud log-brown course, corners
dovetailed log ends in wall material; fine panelization
(2.4 -> 0.45 m) so log walls are continuous and every opening a
regular rectangle, boarded south door pale/distinct from the dark
gable window; east/west doorway and south-gable positions checked
against photos 5/7/9. Regression/detail check: no new invented
detail, no chimney (none evidenced), openings regular.
Skipped: 1886 frame house still not modelled (judge fix 4) -- no
footprint evidence for it; absence remains flagged, not invented.
Candidate = `rounds/stage-5.gltf`, status **PENDING-REJUDGE**.

## Judge reviews

# Judge — 86002321 Ainsworth House (Washakie)

Independent judge (not the sculptor), 2026-12-30. Evidence: nomination
Section 7/continuation text and Photos 1–10 in the NPS cache, README,
sculpt.py, render.png, rounds/stage-1–3.gltf presence. Pass bar: mean
≥3.5, no category <3, Footprint ≥3.

| Category | Score |
|---|---:|
| Massing | 2.5 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.0 |
| Footprint | 3.0 |
| **Mean** | **2.5** |

Verdict: HELD

Identity: correct log-house component (sole candidate, published coords,
~300 m south of modern ranch), but the listed property is two abutting
buildings and the 1886 frame house north is absent — flagged, yet the
shipped model alone does not read as the full Ainsworth House.

Largest discrepancy: roof/massing proportions — the model is a tall,
steep-roofed block (eave 2.9 m, ridge 4.55 m over a 5.9 m width) with
oversized dormers, whereas the 1985 photos show a lower, shallower
metal gable with small low dormers tight to the slope; the pale
clapboard band under both eaves and cream corner posts further invent
a trim scheme the log photos do not show (clapboard is the raised
half-storey/gable treatment, corners are dovetailed log ends).

Regression/detail check: stage-3 panelization/texture produces large
cream triangles and black-and-white bowtie openings across the log
walls — regular door/window rectangles have become irregular
overlapping shapes, a regression regardless of added detail. South
gable boarded upper door + window, expanded east/west doorways, NW gun
portal and cellar openings are present in code but barely legible in
the render; no chimney (correctly none evidenced).

Fixes:
1. Lower/shallow the gable toward the photographed pitch, shrink both
   dormers and seat them lower in the slope, offset as photographed.
2. Remove the continuous pale eave band and cream corner posts; put
   clapboard only where evidenced (half-storey/gables), log-brown
   dovetail corners, horizontal log courses legible.
3. Fix panelization/texture so walls are continuous log brown and every
   opening is a clean regular rectangle (boarded south door distinct
   from the gable window).
4. Keep the frame-house absence flagged; if modelled later it needs its
   own footprint evidence, not an invented extension of this rectangle.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop against nomination Section 7 + photos, sculpt.py and
rounds/stage-5.gltf/render.png. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Render artifacts are not geometry and were not scored.

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

Verdict: HELD

## Largest remaining discrepancy

The listed property is two abutting buildings and the 1886 one-storey frame house abutting the log house to the north is still absent, so the shipped model alone does not read as the full Ainsworth House described in Section 7 and shown in Photos 5/7, however correctly the absence is flagged. Within the log component, the south gable boarded door/window and small offset dormers remain only partly legible, and the 1911 clapboard half-storey is a log-brown proud band rather than a distinct clapboard treatment. Diagonal panelization/bowtie openings in render.png are render artifacts, not geometry, and were not scored.

Identity flag: correct log-house component (sole candidate, published coordinates on centroid, ~300 m south of the modern Greet Ranch per Section 7); incomplete-resource flag — footprint/model cover the log house only, frame portion not modelled; anchor unverified.

Improved vs round 1 (mean 2.50 HELD): lower/shallower roof (eave 2.7 m, ridge 4.25 m), smaller low offset dormers, pale eave band and cream corner posts removed, boarded south door distinct from gable window; no regression, but the missing frame house caps massing/features below the pass bar.

Re-judge did not edit sculpt.py or README.md.
