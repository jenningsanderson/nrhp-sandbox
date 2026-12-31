---
nrhp_ref: '78002834'
name: St. John's Episcopal Church and Rectory
state: wyoming
county: Teton
city: Jackson
address: 132 N. Glenwood
gers_id: 9792a9f7-9e03-4531-a0a9-d2083cbf78ab
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged-with-noncontributing
footprint_evidence: 'two footprints modelled together at documented sizes in west/north
  portions: church candidate 9792a9f7-9e03-4531-a0a9-d2083cbf78ab v2 (point-in-footprint,
  647.0 m2, height 6.70 m) and rectory candidate 7049021d-bfdc-4537-b6c4-f09758a73815
  v2 (14.6 m, 512.9 m2, height 7.05 m); both outlines far exceed the documented church
  (60x24 ft + 14x14 ft sacristy) and rectory (60x25 ft + 26x24 ft leg) and merge the
  noncontributing east parish hall / south frame rectory; anchor is mean of all ring
  vertices of both footprints'
lon: -110.7647833
lat: 43.4815795
eave_height_m: 5.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002834.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002834.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002834
sculpt: sculpt.py
anchor:
  lon: -110.7647833
  lat: 43.4815795
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000b00000018f439d2f4b05bc0d93741e5a9bd4540ca11d7d6f4b05bc06abc19daa5bd45403eaeb25bf0b05bc02224c10aa6bd45405bb05417f0b05bc00012972da3bd45407b0382efecb05bc0b2463d44a3bd4540f8808af4ecb05bc0202cbefca9bd4540321a9e03f0b05bc0f6ac10fba9bd4540ea3c2afeefb05bc0f1ad5978a8bd4540ea08e066f1b05bc0f1ad5978a8bd4540ea08e066f1b05bc0cd2d63f9a9bd454018f439d2f4b05bc0d93741e5a9bd4540
  bbox:
  - -110.764967
  - 43.4813975
  - -110.7644614
  - 43.4817501
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
gers_ids:
- 9792a9f7-9e03-4531-a0a9-d2083cbf78ab
- 7049021d-bfdc-4537-b6c4-f09758a73815
---

# 78002834 - St. John's Episcopal Church and Rectory

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, from SE: rectory east porch/dormers foreground, church + tower behind, cf. nomination rectory looking-west photo) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to shared Wyoming NPS cache 2026-12-31 (no 429); Section 7 read, photos viewed (church looking west/south/north/east, rectory looking west/north; Bldg 3 frame rectory photo is noncontributing and not modelled). Church (1916): one-story log, sanctuary approx 60x24 ft, log gable ends, sharply pitched composition-shingle roof, south log sacristy 14x14 ft capped by bell tower with cross 35 ft above ground, entrance moved from west to east face in 1935, three stained-glass windows, other windows diamond-shaped panes. Rectory (1911): L-shaped two-story log, approx 60x25 ft proper + 26x24 ft leg, log gable ends, steeply pitched asphalt/cedar shingle roof, large covered east porch, smaller west porch, 12-light double-hung sashes, distinctive second-story dormer series.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[78002834]: church candidate `9792a9f7-9e03-4531-a0a9-d2083cbf78ab` v2 (point-in-footprint, 647.0 m2, height 6.70 m) + rectory candidate `7049021d-bfdc-4537-b6c4-f09758a73815` v2 (14.6 m, 512.9 m2, height 7.05 m), modelled together at documented sizes in the west/north portions of the outlines. Both outlines are far larger than the historic buildings and merge noncontributing fabric (east parish hall, south frame rectory per nomination continuation), which is not modelled. footprintProblem: `merged-with-noncontributing` (single value). Anchor is the mean of all ring vertices of both footprints, unverified, never the NRHP point. Exact historic-building placement inside the merged outlines is estimated from documented dimensions, the 25 ft church-rectory separation, and photo orientation; judge should scrutinise placement.

## Stages

1 Massing: log church nave + south sacristy + pyramidal-shingled bell tower with open belfry cap; L-shaped two-story rectory with intersecting steep gables, covered east/west porches, chimney. 2 Openings/features: tower cross (35 ft documented), east church entrance with steps, stained-glass/diamond windows, rectory 12-light windows both floors, tall gabled dormer series on both rectory slopes, doors. 3 Materials: horizontal log courses with pale chinking bands, stone base bands, eave trim.

## Palette / heights

Dark weathered log walls (clapboard texture carries horizontal coursing), dark composition/cedar shingle roofs, blue-green stained-glass accent, pale trim/chinking. Heights: tower cross 11.0 m (35 ft documented), church ridge 7.3 m, rectory eave 5.6 m / ridge 8.7 m estimated from photos vs ML heights 6.70/7.05 m.

## Gaps / unmodelled complex members

Both contributing buildings modelled (not partial). Noncontributing parish hall (east) and frame rectory (south) inside the merged footprints deliberately not modelled; diamond-pane and 12-light sash subdivision abstracted to mullioned panels; interior lateral log braces not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending re-judge)

Judge stage-3 mean 2.80, HELD merged-with-noncontributing/too-big.
Fixes: bell tower rebuilt as a tall tapered shingle-clad spire over the
14x14 ft sacristy with open belfry (dark core, corner posts, arched
openings all faces), pyramidal cap and cross to documented 35 ft
(11.0 m); church windows enlarged and placed on outward faces on both
long elevations (stage-3 south stained-glass windows were offset inward
and hidden -- root cause was the shared outward-reference centre, now
set per building), sacristy windows added; rectory eaves lowered
5.6 -> 4.9 m with taller/wider dormers breaking the eave line, larger
east porch, paler sash/stained glass. Placement verified, not moved:
nave south wall to rectory north wall is 7.2 m (23.6 ft), approx the
documented 25 ft church-rectory separation; the sacristy protrudes south
of the nave, which made the stage-3 SE render read as nearly touching.
Both FOOTPRINTS/anchor unchanged, noncontributing parish hall/frame
rectory still unmodelled, placement inside merged outlines still
estimated and flagged. `candidate.gltf` == `rounds/stage-5.gltf`,
sha256 `356e120e1b4b20f92e689d9fc2398addd72c7c9758760eab8f0d56c2fb39aba6`;
stage-1..3 untouched. Rendered SE (`render_fit.py 55 12`: rectory
dormers/porch foreground, church south stained glass + belfry behind);
tower spire form additionally verified in a SW test render vs the
looking-north/east nomination photos. JUDGE.md/index not edited.

## Judge reviews

# 78002834 — St. John's Episcopal Church and Rectory — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination text/photos in the Wyoming NPS cache, and compared `render.png`
(SE: rectory foreground, church behind) against the nomination photos
(church looking west/south/north/east; rectory looking west/north).
75000216 Leek's Lodge (demolished, no model) skipped per instructions.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (md5
`853c5bad78f1508a597597745e0f6462`, both). `sculpt.py` `FOOTPRINTS` carries
**both** modelled outlines: church `9792a9f7-9e03-4531-a0a9-d2083cbf78ab` v2
and rectory `7049021d-bfdc-4537-b6c4-f09758a73815` v2.

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| **Mean** | **2.80** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Evidence / largest fixes

1. **Bell tower / sacristy — the church's identity is lost (largest fix).**
   Photos/text: 14×14 ft south sacristy capped by a tall, tapered,
   shingle-clad bell tower, open belfry, cross 35 ft above ground,
   dominating the south elevation. In the render the tower is a tiny cupola
   peeking over the rectory roof and the sacristy is illegible; the church
   reads as a plain barn. Rebuild tower at documented height/form, clear of
   the rectory silhouette, with open belfry and legible cross.
2. **Footprint fit 2.0 — merged/too-big, placement estimated.** Both
   outlines (647.0 m² church, 512.9 m² rectory) far exceed the documented
   church (60×24 ft + sacristy) and rectory (60×25 ft + 26×24 ft leg) and
   merge noncontributing east parish hall / south frame rectory (correctly
   unmodelled). Modelling at documented size inside the west/north portions
   is the right call, but exact placement/separation is estimated and the
   render shows the two buildings nearly touching, against the documented
   25 ft church–rectory separation. Verify/adjust placement and gap; keep
   anchor unverified and footprintProblem flagged.
3. **Church openings:** the long church wall in the render is blank brown —
   no stained-glass (three documented) or diamond-pane windows legible on
   that elevation; east entrance door is present but isolated. Add/regularise
   church windows on both long elevations.
4. **Rectory proportions:** model is a tall two-full-storey box with small
   dormers; photos show lower eaves with tall gabled dormers breaking the
   eave line, large covered east porch, and pale-trimmed 12-light sashes.
   Lower/soften massing, enlarge dormers, lighten window trim (currently
   dark teal throughout).
5. Materials are the strongest part: horizontal log courses with pale
   chinking and dark shingle roofs read correctly; keep.

## Re-judge — stage 5 (independent critical, 2026-12-31)

Judge did not sculpt. Read SKILL.md, README, prior JUDGE above, cached
nomination Section 7 + photos, render.png. Candidate ==
rounds/stage-5.gltf verified sha256
`356e120e1b4b20f92e689d9fc2398addd72c7c9758760eab8f0d56c2fb39aba6`.
Both contributing buildings modelled (not partial);
footprintProblem **too-big / merged-with-noncontributing**: both
outlines far exceed documented sizes and merge noncontributing parish
hall/frame rectory (correctly unmodelled), placement inside outlines
estimated, anchor unverified.

| Category | Score | Basis |
|---|---:|---|
| Massing/roof | 3.5 | Tower geometry is now tall tapered shingle spire over sacristy to 35 ft cross, rectory eaves lowered/dormers enlarged; in supplied SE render spire base/sacristy are occluded by rectory and pair reads near-attached, rectory still boxy |
| Openings/bays | 3.5 | South stained-glass arched windows + east church door now visible, rectory regular sash/dormers; diamond-pane and 12-light subdivision abstracted, glass teal |
| Features | 3.5 | Open belfry/cross, dormer series, east/west porches present; porch columns pale/thin vs log posts in photos, tower identity weak from render viewpoint |
| Materials/color | 3.5 | Log courses/pale chinking and dark shingle roofs retained, strongest element |
| Footprint fit | 2.5 | Documented sizes inside merged too-big outlines and nave-rectory gap verified ~23.6 ft vs 25 ft documented, but exact placement estimated and sacristy-rectory gap only ~2.9 m in model |
| **Mean** | **3.30** | |

**Verdict: HELD** — below pass bar and footprint fit <3 (too-big/
merged). No geometry regression vs stage 3; pale porch columns are a
minor overcorrection. Next: render from looking-north/east photo
viewpoints to verify tower/sacristy, log porch posts, and any
placement evidence inside merged outlines. Ship with quality noted.
