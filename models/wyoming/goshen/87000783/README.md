---
nrhp_ref: '87000783'
name: US Post Office--Torrington Main
state: wyoming
county: Goshen
city: Torrington
address: 2145 Main St.
gers_id: 3dd47ebe-994c-4e88-85c3-0a1c38531636
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.18398336666667
lat: 42.06579766666667
eave_height_m: 5.9
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000783.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000783.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000783
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.18398336666667
  lat: 42.06579766666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000007000000dd0e6844c40b5ac03ef669cb6f0845401cbe3be8c80b5ac038c368b16f0845402ee411dcc80b5ac052bbbabe6a08454006cdf808c60b5ac05ef3aace6a0845407d2e0906c60b5ac03b095ba26908454066964e35c40b5ac035046cac69084540dd0e6844c40b5ac03ef669cb6f084540
  bbox:
  - -104.1841374
  - 42.0657237
  - -104.1838506
  - 42.0659117
publishable: false
---

# 87000783 - US Post Office--Torrington Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with nomination photos. No generic generator, no photo textures, no Mapillary needed. Index/county README/queue are the coordinator's; not touched. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos. Section 7: one-story buff brick on raised basement, attic behind parapet; 5-bay symmetrical west front, centered entry up granite steps flanked by square sandstone buttresses, green-marble architrave (fluted pilasters, entablature, stepped frontispiece, bronze rosette), double glass doors+transom; 2 flat-arched steel-sash bays each side, green-marble panels above windows; terra-cotta bas-relief frieze, eagle panel above entry extending above parapet, palmette parapet panels, sandstone coping; red flat-tile hipped roof, flat-roofed dormers aligned over bays (5 front/5 south/3 north); similar side bays; 1966/67 rear addition matching, southward loading wing/platform. Photos confirm front, south side, tile hip + dormers.

## Match decision

Top candidate `3dd47ebe` accepted: point-in-footprint, Overture name 'United States Post Office', L-plan 23.7x20.8 m, 429 m2. Modelled as main block + SE loading wing following outline. Identity confidence high. Footprint fit concern: L notch interpretation (SE wing = loading projection) is inferred from outline+text; original/addition joint not modelled. Anchor unverified.

## Stages

1. Massing: raised basement, main block to parapet, tile hip roof behind parapet, lower SE loading wing, chimney.
2. Openings/features: 5-bay front, marble architrave, steps+buttresses, side/rear/basement windows, loading doors, 13 dormers.
3. Materials/refinement: terra-cotta frieze/belt/coping bands, eagle panel, palmette panels, marble panels above windows. Render viewed: buff block, red tile hip, dormers, loading wing read correctly; hip slope shallower than photo.

## Palette / heights

Buff brick, red clay tile, cream terra-cotta/sandstone trim, green marble/dark sash. Basement 1.0 m, parapet 5.9-6.25 m, hip ridge 8.4 m, chimney 9.0 m — photo proportions. PENDING-JUDGE, not self-judged.

5. Stage-5 fix round (2026-12-30, addressing independent judge HELD 3.10): hip roof lowered/flattened behind parapet (ridge 8.4 -> 7.3 m, chimney 9.0 -> 7.9 m) so parapet/frieze facade dominates; all 13 dormers rebuilt low and FLAT-roofed aligned over bays (5 front / 5 south / 3 north; was tall gabled). Side bays corrected to five south and four-plus-shortened north (marble panels realigned). SE loading wing stepped down: ~10 ft (3.4 m) full-story projection then platform deck at 1.28 m (was 4.1 m full height). Buff brick and tile saturation muted. Regression check: openings regular, no unevidenced complexity; render X/diagonal shading is triangulation artifact. Status: **pending-rejudge**.

## Judge reviews

# Independent judge review — 87000783 US Post Office--Torrington Main

- **Agent role: independent judge** (not the sculptor; separate critical pass per repo `SKILL.md` judge loop, stage-3 candidate scored unchanged).
- Date: 2026-12-30. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
- Evidence: Nomination Text Section 7 read in full; Photos viewed (west front with eagle/frieze/dormers, south side). Render.png viewed (SE three-quarter).

## Scores

| Category | Score |
|---|---|
| Massing / roof | 2.5 / 5 |
| Openings / bays | 3 / 5 |
| Features | 3.5 / 5 |
| Materials / color | 3 / 5 |
| Footprint fit | 3.5 / 5 |
| **Mean** | **3.10 / 5** |

**Verdict: HELD** (mean 3.10; does not meet the pass bar above). Model ships with quality noted either way; below-bar triggers a fix round + independent re-judge.

## Identity check (separate from geometry)

CONFIRMED: point-in-footprint, Overture name 'United States Post Office', L-plan 23.7 x 20.8 m. The L-notch reading (SE wing = loading projection) is inferred from outline+text — provisional interpretation, not an identity doubt. Anchor unverified.

## Largest discrepancy

Roof silhouette: the red-tile hip is modelled as a tall, steep pyramid (parapet 5.9 m to ridge 8.4 m) crowned by 13 prominent gabled dormers. The photos and Section 7 show a low hipped attic roof barely visible behind the parapet with FLAT-roofed dormers aligned over the bays. In the render the roof+dormers dominate the building; in reality the parapet/frieze facade dominates and the roof is recessive. This is a silhouette-detail failure (gabled dormers invented where flat dormers are documented).

## Category notes

- Massing: raised basement, parapet block and lower SE loading wing are the right parts; loading wing at 4.1 m full height is taller/larger than the documented ~10 ft full-story projection stepping down to the platform roof.
- Openings: west five-bay front (centred entry, two flat-arched bays each side) correct; south and north sides modelled with six bays each vs documented five south / four-plus-shortened north. Bay rhythm itself is regular, no overlapping/irregular windows.
- Features: marble architrave, steps+buttresses, eagle panel above parapet, palmette panels, marble panels and frieze/belt/coping bands all present — the strongest part of the model, though the eagle is a plain box hint.
- Materials: buff brick reads too yellow/tan and tile too saturated red vs the muted photos; terra-cotta/sandstone trim and green marble accents are present.

## Regression / detail check

Window/opening geometry is regular rectangles with a consistent bay rhythm in every elevation — no irregular overlapping windows and no complexity added without evidence in the openings themselves. The white X/triangle shading inside windows and the diagonal seams on flat roofs in `render.png` are panelization/render triangulation artifacts, verified against GLTF vertex heights, not geometry regressions. Silhouette details (pediments, dormers, chimneys, awnings, plaques, eagle/quoins where present) were checked individually against the nomination text and photos; discrepancies are named above rather than smoothed over.

## Specific fix instructions for the next round

1. Lower and flatten the hip roof behind the parapet (ridge well below 8.4 m) and rebuild all 13 dormers as low flat-roofed dormers aligned over their bays (5 front / 5 south / 3 north).
2. Correct side bay counts to five south and four-plus-shortened north; step the SE loading wing down to platform height; mute buff/tile saturation.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), 2026-12-30. Evidence re-checked: nomination Section 7 (or substitute/no-digitized status where applicable), cached photos, render.png, and sculpt.py geometry where render triangulation/painter artifacts were in question. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
| Massing / roof | 3 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| Mean | 3.40 |

Verdict: HELD

## Largest remaining discrepancy

The roof silhouette is improved but still not recessive: ridge lowered 8.4 -> 7.3 m and all 13 dormers rebuilt flat-roofed, yet dormer boxes (6.0-6.9 m, caps at 7.03 m) still stand ~0.8 m proud of the 5.9-6.25 m parapet and the red hip still dominates the aerial render, whereas the front/south photos and Section 7 show dormers barely visible behind the parapet with the frieze/eagle facade dominant. The three north dormers are also placed at u=-6/0/6 in sculpt.py, not aligned over the north bays (-9.5/-5.0/-0.5/4.0) as Section 7 requires, and the loading wing gives two south doors plus an east overhead door versus the documented three south doors (one pedestrian, two loading). Side bay counts (five south, four-plus-shortened north), stepped platform and muted palette are now correct.

Identity flag: CONFIRMED — point-in-footprint, Overture name 'United States Post Office', L-plan; the SE-wing-as-loading-projection reading remains a provisional interpretation, not an identity doubt. Anchor unverified.

Fix round vs round 1: IMPROVED (3.10 -> 3.40) — gabled-dormer silhouette error fixed in kind, bays/wing/palette corrected, no regularity regression — but roof/dormer prominence keeps massing at 3 and the mean below the bar.
