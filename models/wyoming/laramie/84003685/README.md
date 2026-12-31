---
nrhp_ref: '84003685'
name: Hynds Lodge
state: wyoming
county: Laramie
city: Cheyenne
address: Curt Gowdy State Park
gers_id: 326a4160-6c91-4e8e-a576-f029ab921cfc
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: top candidate 326a4160-6c91-4e8e-a576-f029ab921cfc v2 named "Hynds
  Lodge" (OpenStreetMap + Microsoft ML Buildings, 260.5 m2, height 3.52 m, score 25.0,
  name-sim 1.00); NRHP locator point sits 49.8 m from the named footprint, but exact
  name plus the 17.6x14.8 m rectangle (porch included) make identity firm
lon: -105.2561421
lat: 41.1966274
eave_height_m: 3.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003685
sculpt: sculpt.py
anchor:
  lon: -105.2561421
  lat: 41.1966274
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000050000009769a09e63505ac07ac2120f289944407a0e76d462505ac0243c461e2d99444019879fa465505ac0e2bc491d2e9944400142356f66505ac03843160e299944409769a09e63505ac07ac2120f28994440
  bbox:
  - -105.2562521
  - 41.196535
  - -105.2560321
  - 41.1967198
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003685 - Hynds Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed (front+gabled end, rear/side in snow; interior not modelled). 1922 lodge of native rough-cut stone laid in courses, 1-1/2 story side gable, rectangular shape, built into a hillside among granite formations (site not modelled); clay tile roof and ridge pole, massive stone chimney at back center, shingled porch roof end. The roof extends over the full front porch with massive stone supports; front facade has four large double-hung 8-over-1 windows with flat stone sills and two modern wooden doors regularly spaced with plain surrounds; four bays on the first-floor gable ends and one window in the half story; porch foundation above grade, roofline at ground level in back; metal fire stairs on the north end. Nomination includes only the lodge.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[84003685]: top candidate 326a4160-6c91-4e8e-a576-f029ab921cfc v2 named "Hynds Lodge" (OpenStreetMap + Microsoft ML Buildings, 260.5 m2, height 3.52 m, score 25.0, name-sim 1.00); NRHP locator point sits 49.8 m from the named footprint, but exact name plus the 17.6x14.8 m rectangle (porch included) make identity firm. footprintProblem: `none` (NRHP point offset recorded, identity firm by name and form). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: stone rectangle, one clay-tile side-gable roof carried over the full front porch, massive stone porch supports, porch deck, massive rear stone chimney. 2 Openings/features: four large front windows and two wooden doors regularly spaced, gable-end windows plus half-story window, rear windows, porch rails and steps, simplified metal fire stairs on the north end. 3 Materials: stone coursing lines, flat stone sills, clay ridge pole, chimney and support caps. Render (SE, front porch + gabled end, matching the nomination photo) viewed and compared: porch piers, roof sweep and gable-end windows read against the photo.

## Palette / heights

Rough-cut stone walls (stone texture), clay-tile roof, dark wood doors/glazing, pale stone trim. Porch eave 3.4 m against Overture height 3.52 m; ridge 7.6 m estimated from photos.

## Gaps / unmodelled complex members

Nomination includes only the lodge; granite formations, hillside and park setting not modelled. Shingled porch roof end and 8-over-1 sash pattern simplified; fire stairs abstracted. No Mapillary needed; NPS photos were sufficient.

## Judge reviews

# Judge review — 84003685 Hynds Lodge

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
README/`sculpt.py` compared against the nomination Section 7 text and photos
in the shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: Curt Gowdy State Park, Laramie County, Wyoming.
  GERS `326a4160-6c91-4e8e-a576-f029ab921cfc` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003685.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003685.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/84003685
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `3696deb7f49b2532f3165d0e5261c676fa22c0c207cfc0b3af407bac1bf8a940`).
- footprintProblem: `none` — exact-name footprint, 17.6 × 14.8 m rectangle
  including the front porch; the NRHP locator point sitting 49.8 m away is
  recorded, identity firm by name and form. Anchor is the footprint
  vertex-mean, never the NRHP point.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.6** |

Verdict: **PASS** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: a below-bar model would still ship with
quality noted; this one clears the bar.

## Reasoning

The 1½-story side-gable stone rectangle, single clay-tile roof carried
over the full front porch on massive stone supports, porch deck/rails/
steps, gable-end bays with half-story window, and massive rear-center
stone chimney all match the front+gabled-end nomination photo; the four
front windows and two regularly spaced doors are present under the porch
(regularity preserved, regression/detail pass clean). Hillside/granite
setting is correctly not modelled.

**Largest discrepancy:** materials — the rough-cut coursed stone renders
as flat dark grey-brown with only horizontal course lines, and the clay
tile roof as one saturated rust-red plane, where the photos show varied
pale ashlar blocks and a textured tile surface with ridge pole; the
8-over-1 sash pattern and shingled porch roof end are also simplified
away.

**Fixes for a later round (optional, not blocking):** lighten/variegate
the stone palette with block joints, mute and texture the clay tile,
show the 8-over-1 front sashes with flat stone sills, and add the
shingled porch roof end and simplified north fire stairs' legibility.
