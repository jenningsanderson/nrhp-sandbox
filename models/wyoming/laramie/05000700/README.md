---
nrhp_ref: '05000700'
name: Mabel Fincher School
state: wyoming
county: Laramie
city: Cheyenne
address: 2201 Morrie Ave.
gers_id: 0387d95c-0837-4ed5-b353-44429528e33b
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: 'reassigned: top candidate a44ac334 245.9 m2 is detached 2001
  metal building; chosen 0387d95c Poder Academy 1317.5 m2, 9.7 m from NRHP point,
  ell plan 65.5x39 m matching documented 220 ft long and 135 ft short components'
lon: -104.8074787
lat: 41.1429671
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000700
sculpt: sculpt.py
anchor:
  lon: -104.8074787
  lat: 41.1429671
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b00000007825bd2ac335ac0bdd584fe539244400927b38bb3335ac0ef0fa5074f9244409595cbebad335ac099bf9d9f3d9244404f37f526ab335ac02d3185bd3f924440410466cfaf335ac0deec6a4d4e9244409595cbebad335ac0bf4351a04f924440d7112cb3ad335ac0377aebb24e9244401fc7c507ac335ac0d7e143e44f9244407854466dac335ac01841632651924440c6ac72fcab335ac030df556a5192444007825bd2ac335ac0bdd584fe53924440
  bbox:
  - -104.8078336
  - 41.1425056
  - -104.8073213
  - 41.1431883
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000700 - Mabel Fincher School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced/sequentially to shared Wyoming NPS cache 2026-12-31; Section 7 continuation sheets read, photos viewed (north side, entrance detail with terra-cotta floral panel, west entrance with AD 1940 inscription). 1940 Art Deco one-story flat-roofed ell-shaped brick school (later Triumph High School): long N-S component facing Morrie Avenue about 220x57 ft, short E-W component facing East 23rd Street about 135x40 ft, full basement, glazed-brick bands (dark brown base, tan middle with contrasting red rows, chevron header band, cream band, fluted terra-cotta coping), inscription extension with raised "MABEL FINCHER SCHOOL / AD 1940" immediately north of the main west entrance with ornate terra-cotta floral panel, similar north entrance, windowless south entrance extension flanked by low brick walls, alternating large 8-light and glass-block windows, concrete sill stringer, brick chimneys, crenellated parapet in photos. Detached 2001 gable-roofed metal multipurpose building at the southeast is noncontributing and NOT modelled. Public Schools in Cheyenne MPS; building-specific nomination.

## Match decision / footprintProblem evidence

Top candidate a44ac334-5855-4539-8545-23d016cf0f95 (245.9 m2, 5.2 m from NRHP point) is the detached 2001 metal building, not the school. Reassigned to second candidate 0387d95c-0837-4ed5-b353-44429528e33b v2 named "Poder Academy" (1317.5 m2, height 4.55 m, 9.7 m from point): its ell outline is 65.5 m (215 ft) along Morrie Avenue with a 39 m (128 ft) deep north component, matching the documented 220 ft / 135 ft components and the L plan in Section 7. Coordinator: index GERS must be 0387d95c, not the top candidate. footprintProblem: `none` (the chosen ell footprint itself matches; reassignment recorded here). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: ell plan (long west bar + north-east wing), flat roof behind parapet, taller inscription extension, low south entrance extension. 2 Openings/features: west entrance portal with floral panel, steps and inscription panel; alternating 8-light/glass-block west windows with basement windows; north entrance portal and windows; windowless south entrance with low walls; regular east-rear windows (undocumented elevation); two brick chimneys. 3 Materials: dark base band, concrete sill stringer, chevron/cream bands with coping, crenellated parapet on west/north, entrance pilasters; brick texture carries the tan colour. Render (NW, north side + west front) viewed: ell massing, entrance towers and banding read against the photos.

## Palette / heights

Tan brick walls (brick texture carries the colour), dark brown base/roof, dark window accent, cream/terra-cotta trim, pale glass block. Parapet 5.4 m (footprint height 4.55 m), entrance/inscription towers 6.9 m, chimneys 7.6 m; estimated from photos.

## Gaps / unmodelled complex members

Detached 2001 metal multipurpose building deliberately not modelled (noncontributing). Inscription/floral terra cotta abstracted as panels (no lettering); east rear elevation undocumented in photos, regular rhythm assumed and labelled here.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.2, footprintProblem
`none`; largest discrepancy the blank entrance/inscription panels),
with `sculpt.py` edited by hand only — embedded `FOOTPRINTS`/anchor/WKB
unchanged, `JUDGE.md` and the county index untouched, judged
`rounds/stage-1..3.gltf` preserved byte-for-byte (the script now builds
only the stage-5 candidate):

- **Floral terra-cotta panels**: both west and north entrance panels
  are now pale raised panels with a darker geometric relief grid and
  central disc, above 4-light divided double-leaf doors.
- **Inscription lettering**: raised dark pixel lettering
  "MABEL FINCHER / SCHOOL AD 1940" on the pale panel of the taller west
  extension (verified reading correctly from the west front).
- **Polychrome band system**: dark base, red rows in a lightened tan
  field, chevron header band of alternating cream/blue/dark-brown/tan
  blocks, fluted cream coping; roof muted so the bands carry the facade.
- **Window bays enlarged** (west 8-light 3.6 m, glass-block 2.0 m with
  dark grid, north 3.2 m) keeping the alternating rhythm regular.
- **Entrances/chimneys**: long flights with low brick cheek walls per
  the detail photo; chunkier capped chimneys.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`87849fbfcc5867047585355983283487a22887d689bdd38979a7e0e456280ba6`,
11,512 triangles); rerunning `sculpt.py` clean (candidate deleted
first) reproduces it. `render.png` (NW, north side + west front,
render_fit az -135 el 14) and a west-front render were viewed against
the nomination photos: floral panel, inscription, chevron banding,
alternating bays and cheek-walled steps read as photographed. Status
remains held pending independent re-judge.

## Judge reviews

# Judge review — 05000700 Mabel Fincher School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos in the shared
Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 2201 Morrie Ave., Cheyenne, Laramie County, Wyoming.
  GERS `0387d95c-0837-4ed5-b353-44429528e33b` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000700.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000700.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000700
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `af45681ce4a4b802bbd3458cb9c5bc6b1fb781517a4a3d97ca3b073f40cff466`).
- footprintProblem: `none` — the chosen ell footprint (65.5 m along Morrie
  Ave., 39 m north component) matches the documented ~220 ft long and
  ~135 ft short components and the L plan; the nearer small candidate is the
  detached 2001 noncontributing metal building, correctly rejected and not
  modelled. This is a single historic building, not a complex-partial: the
  only unmodelled member is that noncontributing detached building.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3
(features 2.5 also fails the no-category-below-3 rule). Ship-everything
applies: it ships with quality noted, and iteration continues.

## Reasoning

The one-story flat-roofed ell massing, taller inscription/entrance
extensions, windowless south entrance with low walls, alternating 8-light
and glass-block windows, basement windows, sill stringer, banded parapet,
crenellation and two brick chimneys are present and correctly placed. But
the two character-defining Art Deco elements are effectively absent: the
ornate terra-cotta floral panels over the west and north entrances are
blank wall-coloured boxes that vanish in the render, and the inscription
extension is a blank pale panel with no "MABEL FINCHER SCHOOL / AD 1940"
reading. The polychrome glazed-brick system (dark brown base, tan field
with red rows, tan/black/blue/red chevron header, cream band, fluted
coping) collapses into generic cream stripes on orange-brown brick under a
dominant dark-brown roof plane, so the facade does not read as the
documented banded Art Deco composition in the photos. North/west windows
also read sparser and smaller than the large glazed bays photographed.

**Largest discrepancy:** blank entrance/inscription panels — the floral
terra cotta and raised lettering that define this building are not legible
at all, and the chevron/polychrome banding is missing with them.

## Stage-5 fix list (concrete)

1. Give both entrance floral panels a real raised terra-cotta face: pale
   panel with a darker geometric/floral relief pattern (abstracted geometry
   is fine, blank is not), sized to the tall panel in the entrance-detail
   photo, above 4-light double-leaf doors.
2. Make the inscription extension read: raised-letter-effect panel (dark
   lettering bars or actual text geometry) for "MABEL FINCHER SCHOOL" and
   "AD 1940" on the taller west extension immediately north of the entrance.
3. Rebuild the band system in colour: dark-brown base, tan field with thin
   contrasting red rows, a distinct chevron header band (alternating
   tan/black/blue/red header blocks), cream band and fluted coping; lighten
   the tan brick and mute the roof so the bands carry the facade.
4. Enlarge/densify west and north window bays to the photographed large
   8-light and glass-block units, keeping the alternating rhythm regular.
5. Verify entrance steps/cheek walls against the detail photo (long flight
   with low brick cheek wall) and size the chimneys to the photos.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Render compared against nomination Section 7/photos in the shared Wyoming
NPS cache. Candidate identity verified: `candidate.gltf` is byte-identical
to `rounds/stage-5.gltf` (sha256
`87849fbfcc5867047585355983283487a22887d689bdd38979a7e0e456280ba6`).
footprintProblem: `none` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.4** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies: it ships with quality noted.

The enlarged alternating bays, cheek-walled entrance steps, relief panel
and inscription lettering are real improvements over stage 3. But in the
render the floral terra cotta reads as a dot grid with a central disc
rather than the tall ornate panel in the entrance-detail photo, the
inscription is edge-on/illegible from the NW view, and the
chevron/polychrome glazed-brick band collapses to a thin dark/cream line
under the dominant dark roof plane.

**Largest regression / remaining discrepancy:** the glass-block bays now
render as blank tan wall panels, losing their pale glazed distinction from
the tan brick field, so the alternating 8-light/glass-block rhythm reads
as dark windows alternating with blank wall.
