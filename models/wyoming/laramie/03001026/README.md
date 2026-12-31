---
nrhp_ref: '03001026'
name: Laramie County Milk Producers Cooperative Association
state: wyoming
county: Laramie
city: Cheyenne
address: 2311 Reed Ave.
gers_id: 6f076280-fa73-4f76-8c02-0a7147d486f0
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 6f076280-fa73-4f76-8c02-0a7147d486f0 v2 named 'Laramie
  County Milk Producers Cooperative Association' (OSM+Microsoft ML, dist 14.3 m, 495.8
  m2, height 5.93 m, score 50.7); stepped outline main block approx 20.6x20.5 m plus
  south additions matches documented halves and additions; match-record address 1122
  W. 23rd St. appears copied from Texas Oil, nomination address 2311 Reed Ave. used
lon: -104.8260177
lat: 41.1367987
eave_height_m: 7.8
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001026
sculpt: sculpt.py
anchor:
  lon: -104.8260177
  lat: 41.1367987
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000d000000fa13f0c6dd345ac0ae13f29c8891444051f4c0c7e0345ac0626875728691444011397d3ddf345ac083ad6de580914440a0f60082de345ac0ed77cd5081914440dce33be7dd345ac024ab6c697f914440cad70a3fdd345ac0303f81c17f914440e26190aadc345ac019d5d8147e914440a74c7b94db345ac09b3d2bc47e914440a1ce26d1dc345ac09f1c0588829144402ae67ba1db345ac09959958e839144400092448adc345ac04aca822e86914440063873fedc345ac039317fe085914440fa13f0c6dd345ac0ae13f29c88914440
  bbox:
  - -104.8262195
  - 41.1366602
  - -104.8259021
  - 41.1369816
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001026 - Laramie County Milk Producers Cooperative Association

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed. Two-story red common-bond brick factory/warehouse, flat roof, north half 56x32 ft and south half 64x33.5 ft; west Reed Ave facade with raised watertable and story band, cement-capped parapet signboard (lettering abstracted), north-end pedestrian entrance and south-end main entrance with ramp; regularly spaced 1-over-1 windows; east rear freight doors/dock; bricked arched south entries; elongated cement-block south addition 48x16 ft with overhead door and shed-roof brick coal bin west of it.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[03001026]: top candidate 6f076280-fa73-4f76-8c02-0a7147d486f0 v2 named 'Laramie County Milk Producers Cooperative Association' (OSM+Microsoft ML, dist 14.3 m, 495.8 m2, height 5.93 m, score 50.7); stepped outline main block approx 20.6x20.5 m plus south additions matches documented halves and additions; match-record address 1122 W. 23rd St. appears copied from Texas Oil, nomination address 2311 Reed Ave. used. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: stepped two-story main block, cement-block south addition, coal bin. 2 Openings: west window rhythm, entrances and ramp, east freight doors/dock, bricked entries, overhead door. 3 Materials: parapet signboard bands, raised-brick story band, watertable/base bands, cement caps. Brick texture carries the red-brick colour.

## Palette / heights

Two-story brick factory/warehouse with south additions; eave 7.8 m estimated from photos and Overture height 5.93 m, parapet 8.1 m; pending judge (see README).

## Gaps / unmodelled complex members

All footprint components modelled; sign lettering abstracted, south concrete dock in the ell (outside footprint) not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.4; largest discrepancy
the missing ramp), with `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte (the
script now builds only the stage-5 candidate):

- **Full-length steel ramp** (largest discrepancy): the short flat
  platform is replaced by the photographed inclined handicapped ramp —
  0.9 m entrance platform at the south-end main door, 1.55 m wide deck
  descending northward along most of the west facade to a flat low end
  near the north pedestrian bay (deck follows the stepped west wall),
  black inclined top/mid rails, balusters and support posts, plus the
  short stair flight dropping south from the platform.
- **Signboard slimmed**: pale band reduced from 6.75–8.1 m (including
  parapet) to 6.5–7.25 m on west/south only, under a dark brick parapet
  strip with a thin cement cap, as photographed.
- **No roof stripe**: parapet/watertable banding now follows only the
  exposed perimeter of the stepped halves, never the shared junction,
  and one coplanar flat roof plane covers both halves.
- **Eave re-checked**: lowered 7.8 → 7.3 m (parapet 8.1 → 7.6 m), window
  heights shifted down in step with the regular rhythm preserved; the
  Overture height 5.93 m still reads low for two stories plus the
  signboard parapet against the photos, so it was not adopted outright.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`86ce99804b9516270fb482cc76f785eea306c2801e4f99fc3687a3a482dbe5e9`,
2,430 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (west facade, render_fit az 150 el 14) was
viewed against the nomination photos: ramp diagonal, slim signboard
under brick parapet, regular windows and south additions all read as
photographed; sign lettering remains abstracted. Status remains held
pending independent re-judge; front-matter heights above are the stage-3
values for the coordinator to update.

## Judge reviews

# Judge review — 03001026 Laramie County Milk Producers Cooperative Association

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against the nomination Section 7 text and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 2311 Reed Ave., Cheyenne, Laramie County, Wyoming (nomination
  address; the match record's address appears copied from Texas Oil).
  GERS `6f076280-fa73-4f76-8c02-0a7147d486f0` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001026.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001026.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/03001026
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `331524c5be266a12907ec51f9b34721c3990c8bbad2bc88910b8e948458c78f1`).
- footprintProblem: `none` — named footprint; stepped outline (main block
  approx. 20.6 × 20.5 m plus south additions) matches the documented north
  half 56 × 32 ft, south half 64 × 33.5 ft, cement-block addition 48 × 16 ft
  and coal bin 24 × 14 ft, and every footprint component is modelled.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.4** |

Verdict: **HELD** (below the bar on mean) — bar is mean ≥ 3.5, no category
< 3, footprint fit ≥ 3. Ship-everything still applies: the model ships with
these quality scores and verdict noted, and a fix round addressing the
largest discrepancy below should follow, then independent re-judge.

## Reasoning

The stepped two-story red-brick main block, elongated cement-block south
addition with overhead door, and shed-roof coal bin are present at the right
relative sizes; the west Reed Ave. facade has its regular 1-over-1 window
rhythm, north-end pedestrian entrance, south-end main entrance, raised
watertable/story band and parapet signboard band; east freight doors/dock
and bricked arched south entries are in place. Window regularity is
preserved and no complexity was added without evidence.

**Largest discrepancy:** the main entrance's long steel ramp, which in the
photos runs diagonally along much of the west facade, is modelled only as a
short flat platform in front of the door — the facade's most prominent
feature is effectively missing. Secondary: the parapet signboard band is
deeper and paler than photographed and the banding around the two roof
halves leaves a spurious stripe across the roof; the 7.8 m eave also sits
tall against the 5.93 m Overture height.

**Fixes for the next round:** model the full-length ramp with its railing
along the west facade; slim the signboard band and stop the half-by-half
banding from crossing the roof; re-check eave height against the photos.

---

## Independent stage-5 re-judge (2026-12-31)

Independent re-judge (did not sculpt or make the stage-5 fix). Render and
`sculpt.py` compared against the nomination Section 7 text and photos in the
shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 03001026 Laramie County Milk Producers Cooperative Association
  (Antiques Central), 2311 Reed Ave., Cheyenne, Laramie County, Wyoming.
  GERS `6f076280-fa73-4f76-8c02-0a7147d486f0` v2.
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-5.gltf` (sha256
  `86ce99804b9516270fb482cc76f785eea306c2801e4f99fc3687a3a482dbe5e9`).
- footprintProblem: `none` — named footprint; stepped outline matches the
  documented north half 56 × 32 ft, south half 64 × 33.5 ft, cement-block
  addition 48 × 16 ft and coal bin 24 × 14 ft, and every footprint
  component is modelled.

### Scores (stage 5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PASS** — meets the bar exactly (mean ≥ 3.5, no category < 3,
footprint fit ≥ 3), up from stage 3's HELD 3.4. Ship with these scores
noted; the discrepancy below is worth a further round if iteration
continues, but does not hold the model.

### Reasoning

The stage-5 fix addresses the stage-3 largest discrepancy: the inclined
steel ramp with railings, entrance platform and south stair flight now runs
along most of the west facade as photographed, the signboard band is
slimmed under a brick parapet strip, the roof reads as one flat plane
(a faint seam line at the half junction remains in the render), and the
eave is lowered to 7.3 m. Regression/detail check: no complexity added
without evidence; window shapes stay regular; the stepped two-story brick
main block, cement-block south addition, shed-roof coal bin, east freight
doors/dock and bricked arched south entries are all present. Secondary
issues: the ramp is longer and flatter than photographed (it reaches
nearly to the north pedestrian bay, where the photo ramp ends well short of
it, so the diagonal reads weakly), and the signboard is now arguably
over-slimmed and beige where the photos show a taller, bright-white band
(lettering abstracted).

**Largest discrepancy:** the west (Reed Ave.) facade bay rhythm — the model
has 6 upper windows grouped 3 + 3 with a gap at the half junction and 5
lower windows, where the nomination photos show 8 evenly spaced upper
1-over-1 windows and 6 lower windows plus bricked/boarded bays, including a
window south of the main entrance that the model omits; the modelled
windows are also cross-divided rather than 1-over-1. Correcting the west
bay count/spacing (and sash division) is the first fix for any next round,
followed by shortening/steepening the ramp and restoring the signboard's
height and white colour.
