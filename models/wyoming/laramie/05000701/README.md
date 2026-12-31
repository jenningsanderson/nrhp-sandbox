---
nrhp_ref: '05000701'
name: Deming School
state: wyoming
county: Laramie
city: Cheyenne
address: 715 W. Fifth Ave.
gers_id: 2469b849-53f2-4519-85e4-9aa9133b2243
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 2469b849 point-in-footprint score 90, 1660.4 m2,
  height 4.78 m, 83 m long I-plan with rounded south gym wall matching 280 ft documented
  length and 1948/1952 additions
lon: -104.8293769
lat: 41.1502409
eave_height_m: 5.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000701.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000701.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000701
sculpt: sculpt.py
anchor:
  lon: -104.8293769
  lat: 41.1502409
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000026000000cf4d9b711a355ac06d76ffb341934440b0e99cfa1b355ac01473b5ba41934440fee208081c355ac00c6d4ac33a934440cf92b6a71a355ac0fa2f6bbd3a934440a51309a61a355ac0f33ee99f3b934440053c1f5418355ac0f943d8953b934440c47aa35618355ac05fe16e5a3a934440a6d7c11c18355ac0a1a2ea573a9344402f76b11f18355ac00c59ddea399344408934e0e217355ac0a7655a5139934440b900344a17355ac0722486d33893444065a6b4fe16355ac0360cd58338934440f4ed6eaf16355ac0cb6f873c38934440bfdaac5516355ac0cb417518389344406c6924f815355ac01308e00b38934440bff451a115355ac060014c193893444025bd5e5015355ac0602f5e3d3893444043bf000c15355ac0bf93bb7438934440badbf5d214355ac0adb200b738934440781a7ad514355ac0b31314f5389344402b0a05b614355ac0725298f7389344406ccb80b314355ac08904f8133a934440c084c08014355ac0f44421133a9344409605137f14355ac0b89c01e43a934440e42c91b014355ac04d5cd8e43a934440840d4faf14355ac0ac4a6c883b93444040a4dfbe0e355ac01158946d3b9344409fc321c00e355ac023dd2ae33a9344408828cbb50d355ac0a65f22de3a934440f368f4b40d355ac0e8d8e66b3b934440a0c959330d355ac0299a62693b9344405e08de350d355ac059805b1c3a934440ca935ade0b355ac047437c163a934440e8da17d00b355ac0fcd4c27641934440a6b73f170d355ac07952cb7b4193444064f6c3190d355ac07ab42737409344408d8c1f741a355ac02c17e07140934440cf4d9b711a355ac06d76ffb341934440
  bbox:
  - -104.8298359
  - 41.1501479
  - -104.828846
  - 41.1504434
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000701 - Deming School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced/sequentially to shared Wyoming NPS cache 2026-12-31; Section 7 continuation sheets read, photos viewed (north facade entrance, south/playground side with east addition). 1945 Art Deco/International one-story flat-roofed common-bond tan brick school, original component about 280x57 ft, 1952 brick additions (85x25 ft) at east and west ends forming a capital-I plan with east/west entrances and concrete stoops, 1948 gymnasium/auditorium with rounded brick south wall, brick parapet with fluted cast-stone coping, geometric decorative brick band above the windows, cast-stone sill band with lighter brick below, north main entrance with brick pilasters, raised parapet, geometric ornament and "Deming School A.D. 1945" signboard, regularly spaced pilasters capped with concrete, window banks of narrow two-light units with large opaque panels above alternating with glass block, tall rectangular chimney near the north side, south twin-leaf doors to the playground, some south windows filled and some with metal awnings. Public Schools in Cheyenne MPS; building-specific nomination.

## Match decision / footprintProblem evidence

Top candidate 2469b849-53f2-4519-85e4-9aa9133b2243 v2 (1660.4 m2, height 4.78 m, score 90, point-in-footprint): 83 m (272 ft) overall length against the documented ~280 ft, I-plan end additions, and the rounded south gym wall is explicit in the outline. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: I-plan main bar + east/west additions, rounded-south-wall gym prism, flat roofs behind parapets, raised north entrance parapet block. 2 Openings/features: north entrance with signboard panel, disc ornament and steps; north window banks with opaque upper panels alternating glass block; addition north banks; east/west entrances with stoops and flanking windows; south playground door, windows with some filled panels and awnings; gym arc windows; tall chimney. 3 Materials: lighter base and cast-stone sill band, geometric band above windows, fluted parapet coping band, north pilasters with caps, entrance pilasters; brick texture carries the tan colour. Render (north facade) viewed: long low I-plan massing, raised entrance and bank rhythm read against the photos.

## Palette / heights

Tan common-bond brick walls (brick texture carries the colour), grey-brown flat roof, blue-grey window accent, pale cast-stone trim/glass block. Parapet 5.3 m (footprint height 4.78 m), gym 6.0 m, entrance parapet 6.4 m, chimney 8.6 m; estimated from photos.

## Gaps / unmodelled complex members

Single building with its 1948/1952 additions modelled as one matched building. Signboard lettering and geometric brick pattern abstracted as panels/bands; playground/fencing are site features, not modelled.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 3.3, footprintProblem
`none`; largest discrepancy the sparse north window banks), with
`sculpt.py` edited by hand only — embedded `FOOTPRINTS`/anchor/WKB
unchanged, `JUDGE.md` and the county index untouched, judged
`rounds/stage-1..3.gltf` preserved byte-for-byte (the script now builds
only the stage-5 candidate):

- **North banks rebuilt** as wide near-continuous groups: narrow
  two-light units below large pale opaque upper panels at the
  photographed proportions, alternating with gridded glass-block bays,
  pilasters realigned to the regular 6 m bank rhythm; addition north
  faces and south banks follow the same proportions.
- **Materials**: brick lightened toward tan common-bond; base band
  reduced to lighter brick below a narrow cast-stone sill band;
  geometric band above the windows is now a patterned alternating
  dark/cream strip, fluted coping kept subtle.
- **Entrance sharpened**: taller raised parapet (6.4 → 7.0 m) with
  brick pilasters, signboard with raised "DEMING SCHOOL / A.D. 1945"
  lettering, geometric disc panel below it, twin-leaf doors with
  transom, long step flight with cheek walls.
- **Additions/gym checked** against the south/playground photo:
  opaque-panel banks and stoop cheek walls at the east/west entrances,
  gridded glass-block gym arc windows, chunkier chimney cap.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`a6538cd67a8d5f75bbebbfe379c656c14a5800415511d2a16473e71f8e70fba5`,
8,267 triangles); rerunning `sculpt.py` clean (candidate deleted
first) reproduces it. `render.png` (north facade, render_fit az -90
el 10) was viewed against the nomination photos: continuous opaque
banks, pilaster rhythm and pilastered entrance read as photographed.
Status remains held pending independent re-judge; front-matter heights
above are the stage-3 values for the coordinator to update.

## Judge reviews

# Judge review — 05000701 Deming School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos in the shared
Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 715 W. Fifth Ave., Cheyenne, Laramie County, Wyoming.
  GERS `2469b849-53f2-4519-85e4-9aa9133b2243` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000701.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000701.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000701
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `e00504312fd1cf38eb1a89b32d88f074f5afc7670f8642233d186dc797a18acc`).
- footprintProblem: `none` — point-in-footprint, 83 m (272 ft) overall
  against the documented ~280 ft, capital-I plan from the 1952 east/west
  additions, and the rounded south gym wall is explicit in the outline.
  The 1948 gym and 1952 additions are modelled as part of the one matched
  building, so this is not a complex-partial pass on a component alone.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.3** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies: it ships with quality noted, and iteration continues.

## Reasoning

The long one-story flat-roofed I-plan, rounded-south-wall gym, raised north
entrance parapet with signboard panel and disc ornament, regularly spaced
pilasters, alternating window banks/glass block, east/west addition
entrances with stoops, south playground doors with some filled windows and
awnings, tall chimney, sill band, geometric band and parapet coping are all
present. In the render, however, the north facade reads as a sparse row of
small blue windows on orange-brown brick: the photographed facade is a
near-continuous bank of narrow two-light units under large pale opaque
panels, divided by brick pilasters, on tan common-bond brick. The pale
base band is too tall/bright (lighter brick below the sill, not a stone
plinth), the signboard lettering does not read, and the entrance block is
too low and wide against the stepped, pilastered entrance in the photo.

**Largest discrepancy:** north window banks — too sparse, too blue and too
small, with the opaque upper panels and pilaster rhythm not reading, so the
facade loses its defining horizontal bank character.

## Stage-5 fix list (concrete)

1. Rebuild north banks as wide, near-continuous groups: narrow two-light
   units below large pale opaque panels, alternating with glass-block bays,
   at the photographed width/height and regular pilaster spacing (keep the
   rhythm regular — regression/detail check).
2. Lighten the brick toward tan common-bond and reduce the base band to
   slightly lighter brick below a narrow cast-stone sill band; make the
   geometric decorative band above the windows a distinct patterned strip,
   not a plain cream stripe, and keep fluted coping subtle.
3. Sharpen the main entrance: narrower/taller raised parapet, brick
   pilasters either side, legible "Deming School A.D. 1945" signboard
   (raised-letter effect), geometric ornament above, twin-leaf doors and
   the photographed step flight with cheek walls.
4. Check east/west addition entrances and flanking banks against the east
   side photo, and the gym's rounded wall/windows and tall chimney position
   against the south/playground photo.

## Independent stage-5 re-judge (2026-12-31, not the sculptor)

Render compared against nomination Section 7/photos in the shared Wyoming
NPS cache. Candidate identity verified: `candidate.gltf` is byte-identical
to `rounds/stage-5.gltf` (sha256
`a6538cd67a8d5f75bbebbfe379c656c14a5800415511d2a16473e71f8e70fba5`).
footprintProblem: `none` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.5** |

Verdict: **PUBLISHABLE** — meets the bar (mean ≥ 3.5, no category < 3,
footprint fit ≥ 3), at the threshold.

The rebuilt north banks now read as photographed: wide pale opaque upper
panels over dark two-light units, alternating with gridded glass-block
bays at a regular pilaster rhythm, on lightened tan brick with a reduced
base band; the entrance is taller and pilastered with signboard lettering
and cheek-walled steps, and the rounded gym and chimney sit correctly
behind.

**Largest regression / remaining discrepancy:** the opaque upper panels
read somewhat as blank roller blinds and the lower window units are
shorter/darker than the photographed narrow two-light bank; the signboard
lettering is garbled at render scale and the geometric disc ornament
below it renders as a blank pale panel, with the patterned geometric band
still reading as plain cream strips.
