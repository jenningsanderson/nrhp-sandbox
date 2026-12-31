---
nrhp_ref: '98001035'
name: Manges Cabin
state: wyoming
county: Teton
city: Moose
address: S end of park SE of Taggart Lake
gers_id: 61de2795-3633-4114-8a75-e3bf00870a03
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: named candidate 61de2795 v2 Manges Cabin (2.4 m, 79.4 m2, height
  2.51 m, score 62.6, name-sim 1.00, OSM+Microsoft ML); outline 10.06x7.84 m is the
  wide-eaved roof plan, log walls modelled inset 7.4x4.8 m under 5-ft eaves reaching
  the outline
lon: -110.7338693
lat: 43.6984199
eave_height_m: 3.1
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001035
sculpt: sculpt.py
anchor:
  lon: -110.7338693
  lat: 43.6984199
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000005000000d5438f73f6ae5bc06638544266d9454010560850f8ae5bc0019bbd7d67d94540154152faf8ae5bc02b685a6265d94540db2ed91df7ae5bc09105f12664d94540d5438f73f6ae5bc06638544266d94540
  bbox:
  - -110.7339464
  - 43.6983689
  - -110.7337922
  - 43.6984708
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 98001035 - Manges Cabin

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate = `rounds/stage-5.gltf`, sha256-verified (rounds/stage-1..3 retained)). Rendered SE/east-gable with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos and HABS elevations. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Stage-3 judge mean 3.00 (massing 3.5, openings 2.0, features 2.5, materials 3.0, footprint 4.0), FAIL below pass bar; stage-5 fix applied per JUDGE.md largest fixes, not yet re-judged. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 + continuation + HABS read; photos viewed)

Text+Photos fetched cache-first sequentially (paced, no 429) to the shared Wyoming NPS cache 2026-12-31; Section 7, continuation sheet and the HABS WY-22 sheets embedded in the Text PDF read, photos viewed (interior, east gable view W, views NE/SE, east gable detail). 1911 one-and-one-half-story hewn square-notched log cabin on a dry stone foundation, rectangular plan, steep front-gable roof of double-layer random-width boards over log purlins, very wide open eaves hanging five feet over the walls on large log brackets, exposed purlin ends, mud/sand daubing secured with small poles. East gable: centered vertical-plank Z-brace door, exterior ladder immediately left to the large shuttered second-story opening (functional vertical-plank shutters), small metal stovepipe above. South wall window opening toward the east end, north wall similar opening west of center, west gable centered window below a vertical-plank half-story door. HABS section: first floor 7'-8", total about 19'-2".

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[98001035] top candidate `61de2795-3633-4114-8a75-e3bf00870a03` v2 named "Manges Cabin" (OpenStreetMap + Microsoft ML Buildings, 79.4 m2, height 2.51 m, score 62.6, dist 2.4 m, name-sim 1.00) — identity firm by name and position. The 10.06x7.84 m outline is the wide-eaved roof plan (the 2.51 m height reads the low eave tips), so the log walls are modelled inset at 7.4x4.8 m with roof planes reaching the outline, not stretched to it. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: inset log box, gable triangles, steep board roof planes to the outline eaves with low tips, exposed purlin ends under both gable overhangs. 2 Openings/features: east plank door, shuttered loft opening with open plank shutters, exterior ladder, stovepipe, west half-story door and window, south and north window openings. 3 Materials: stone foundation band, log-course shadow lines, square-notch corner stacks, stepped log eave brackets on all sides. Render viewed: steep wide-eaved roof, east gable door/loft opening and log coursing read against the photos/HABS east elevation.

5 Fix (judge largest: glazed east openings, dotted brackets, plain roof): narrow solid Z-brace plank door, tall closed vertical-plank shuttered loft opening with split/ledges, thick exterior ladder standing off the wall, large round purlin ends with pale end grain, continuous thick diagonal log eave/gable brackets, board-roof battens + horizontal seams + eave/gable fascia; west half-story door likewise solid plank, other openings dark panels without glazing crosses. Footprint/anchor unchanged. Fresh `render.png` viewed.

## Palette / heights

Weathered brown hewn logs (clapboard texture carries horizontal log coursing), grey-brown board roof, dark openings. Heights: HABS total about 19'-2" (5.84 m) modelled as 5.9 m ridge; wall top 3.1 m, eave tips 2.05 m at the 5-ft overhang.

## Gaps / unmodelled complex members

Single-building listing; removed barn/tourist cabins and modern corral/tack room are not modelled. Window glass was already missing at nomination; openings modelled dark with board frames. No Mapillary needed; NPS photos + HABS were sufficient.

## Judge reviews

# 98001035 — Manges Cabin — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`/`README.md`, building
`README.md`, nomination Section 7 + continuation (incl. HABS WY-22) and photos
in the Wyoming NPS cache, and compared `render.png` against them.
footprintProblem: `none`.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`8c64f5e04466c7ed7218d23abf6b41130ee25a84ac70cdab7447e3bd9929607a`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 2.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.00** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **East gable openings read as glazing (largest).** Documented/photo: narrow
   centered vertical-plank Z-brace door with the large shuttered second-story
   opening directly above it (functional vertical-plank shutters, east-gable
   detail photo shows a tall stacked plank pair) and an exterior ladder nailed
   immediately left of the door. Render shows a wide four-pane glazed door and a
   square four-pane glazed loft window; the shutters and ladder do not read at
   all on the gable. Replace both with solid plank panels (Z-brace, closed or
   clearly open plank shutters), narrow them, and make the ladder legible
   against the east wall.
2. **Eave brackets/purlins are dotted blocks.** Photos/HABS: very wide open
   eaves on large log brackets with big exposed round purlin ends under the
   gable overhangs. Render shows rows of small floating square blocks along
   both eave edges — a perforated trim, not structure. Enlarge/round the
   purlin ends, space them as purlins, and give the side eaves continuous
   diagonal log brackets reaching the wall.
3. **Roof planes are plain and asymmetric in read.** The south plane is a flat
   featureless grey sheet and the north plane collapses to a thin protruding
   line past the gable; no board/batten coursing of the double-layer
   random-width board roof. Add board seams/battens, roof thickness/fascia at
   the eave tips, and check the north plane's extent.
4. Keep: steep front gable, 5-ft eaves reaching the named roof-plan outline
   with log walls correctly inset, 5.9 m ridge vs HABS ~19'-2", stovepipe,
   dark hewn-log coursing — those are right.

---

## Independent re-judge after stage 5

Independent critical judge (did not sculpt). Read `SKILL.md`, building
`README.md`, prior `JUDGE.md`, nomination text in the Wyoming NPS cache
(Section 7 + continuation), and compared `render.png` against them.
footprintProblem: `none`.

Verification: `candidate.gltf` == `rounds/stage-5.gltf` (sha256
`3209107d20deabd69023848b49887648e74f16e35fc6a39cabecf075272cd1c9`, both).

### Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 2.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.10** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

### Largest fixes

1. **East openings still read as glazing, and the ladder is on the wrong
   side (largest).** Nomination: centered vertical-plank Z-brace door,
   exterior ladder "immediately left of the main door" to the large
   shuttered second-story opening with functional vertical-plank shutters.
   In the SE/east-gable render the door is offset from center, the ladder
   stands to the viewer's right (north) of it, and both door and tall loft
   opening remain dark, light-trimmed, divided panels that read as glazed
   sash, not solid planks. Center the door, move the ladder to its left
   (south), and make both panels unmistakably solid weathered plank
   (Z-brace / shutter ledges, no dark glass field).
2. **Brackets still dotted; north roof plane collapses.** Round pale purlin
   ends now read, but the eave/gable brackets remain rows of small square
   blocks floating off both edges, and the north roof plane still reduces
   to a thin protruding stick past the gable while the south plane carries
   two thick black diagonal straps that are not the documented double-layer
   random-width board roof. Give continuous diagonal log brackets reaching
   the wall, restore a full north plane with fascia/thickness, and replace
   the black straps with subtle board seams.
3. Keep: steep front gable, 5-ft eaves to the named roof-plan outline with
   log walls inset, ridge height vs HABS, stovepipe, log coursing and
   square-notch corners. Regression check: ladder/purlins/board lines are
   genuine gains over stage 3; the black roof straps and mirrored ladder
   are new defects, not complexity to keep.
