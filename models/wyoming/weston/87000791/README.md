---
nrhp_ref: '87000791'
name: US Post Office--Newcastle Main
state: wyoming
county: Weston
city: Newcastle
address: W. Main St. and Sumner Ave.
gers_id: 70296b10-bc21-4a37-8fdc-1c44c72900cf
status: finished
held_reason: null
lon: -104.2027064
lat: 43.8551467
eave_height_m: 5.3
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000791.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000791.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000791
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.2027064
  lat: 43.8551467
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 010300000001000000050000005e521097f70c5ac016fc36c478ed4540cd295ceafb0c5ac0cab2165575ed4540f10577b1fa0c5ac031ccae2072ed4540822e2b5ef60c5ac07c15cf8f75ed45405e521097f70c5ac016fc36c478ed4540
  bbox:
  - -104.2028757
  - 43.8550454
  - -104.2025371
  - 43.855248
publishable: true
---

# 87000791 - US Post Office--Newcastle Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with nomination photos. No generic generator, no photo textures, no Mapillary needed. Index/county README/queue are the coordinator's; not touched. Status: **PENDING-REJUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos. Section 7: one-story red brick on raised basement, flat built-up tar roof; symmetrical 7-bay north front, slightly projecting central 5 bays, 1 bay per end wing; centered entry, fluted pilasters + pedimented frontispiece, double 10-light doors + 6-light transom, 5 granite steps; blind brick arches over 2 window bays flanking entry each side, limestone lintels/keystones/sills, 12-over-12 sash; limestone fretwork frieze, cornice, parapet balustraded over centre / solid over wings, limestone coping; sides 4 bays; rear loading vestibule/platform (1967). Photos (May 1984): SE/S/SW views confirm massing, balustrade, side bays.

## Match decision

Top candidate `70296b10` accepted: point-in-footprint, Overture name 'Newcastle Post Office', 24.2x12.4 m, 300 m2. Identity confidence high. Footprint fit concern: depth 12.4 m gives side bays tighter than photos suggest; no better candidate (next are unnamed, off-point). Anchor unverified.

## Stages

1. Massing: raised basement, main block, central salient, flat roof behind parapet perimeter, rear loading platform.
2. Openings/features: entry+pediment+steps, blind-arch flanking windows, wing/side/basement/rear windows, loading doors.
3. Materials/refinement: limestone frieze/water table/coping bands, balustraded central parapet alternating brick battlements, solid wing/side parapets, limestone panels over wing/side windows. Render viewed (rear three-quarter): flat roof, balustrade and rear platform read correctly; parapet slab initially covered roof, fixed to perimeter before stage-3 save.

## Palette / heights

Red brick (brick texture), limestone trim, dark sash, dark flat tar roof. Basement 1.05 m, eave/cornice 5.3 m, parapet top 6.1 m — estimated from photo proportions; no documented heights. PENDING-JUDGE, not self-judged.

## Stage 5 fix round (pending-rejudge)

Judge mean 3.20 HELD; largest discrepancy = balustraded parapet +
rear-view render. Candidate saved as `rounds/stage-5.gltf`;
render.png re-rendered from the north-front photo viewpoint
(render_fit az -110, elev 12, z-buffered; flat-shaded colours, wall
texture averaged so brick reads pale in the render only).

- Judge fix 1 (replace alternating battlements with a continuous
  balustrade) NOT applied as written: Section 7 p.7-2 states the
  central parapet "consists of alternating brick battlements and
  limestone balustrades" and the front photo confirms it. Instead
  the battlements were narrowed and the balustrade sections made
  legible (top/bottom rails + balusters), limestone coping kept.
- Blind arches now read as arches: brick blind-arch panels with
  stone surrounds enclosing regular 12-over-12 sash + limestone
  lintel bands; entry frontispiece verified/strengthened (fluted
  pilasters with capitals, stone pediment, inscribed lintel field,
  5 granite steps, iron railings).
- Rear loading vestibule shrunk (depth 3.4->2.6 m, height 3.4->3.0 m,
  thinner roof) with regular rear sash flanking the loading doors.
- Brick desaturated; limestone fretwork/dentils under front cornice;
  wing limestone panels flattened.
- Regression/detail check: 7-bay front rhythm unchanged, sash
  regular rectangles in the z-buffered render (stage-3 white shards
  were painter-sort artefacts). Nothing reverted.

## Judge reviews

# Judge review — 87000791 US Post Office--Newcastle Main

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 3.5
- Openings/bays: 3.0
- Features: 2.5
- Materials/color: 3.0
- Footprint fit: 4.0
- **Mean: 3.20**
- **Verdict: HELD**

## Evidence checked

Section 7 + Photos viewed (SE, south/front, SW). One-story red brick on raised basement, flat tar roof, symmetrical 7-bay north front, central salient, blind arches, limestone frieze/cornice, balustraded centre parapet, side 4 bays, 1967 rear loading addition. Front bay counts verified in sculpt.py since render shows rear.

## Identity check

Confident identity: point-in-footprint, Overture name 'Newcastle Post Office', 24.2x12.4 m. Anchor unverified only. Not assumptive/provisional.

## Largest discrepancy

Balustraded parapet over the centre is modelled as alternating solid brick battlements and short rails — the photos show a continuous limestone balustrade; this invents a crenellated silhouette the building does not have. Render also chooses the rear three-quarter, hiding the 7-bay front that is the identity facade.

## Regression / detail check

Stage 1 -> 2 -> 3 compared via rounds/ and render.png (candidate =
stage 3). Stage-3 refinement adds bands/trim/features, but a detail
regression is visible across the render: diagonal panelization lines and
white/black triangular shards inside window/door openings make regular
rectangular/arched openings read as irregular broken shapes. Complexity
added without evidence (invented/unevidenced elements noted in fixes) is
counted as a defect even where it raises nominal feature count.
Silhouette details (statues/finials, chimneys, dormers, parapets,
signage/ornament) were checked against Section 7/photos as listed below.

## Specific fixes for next round

1. Replace alternating battlements with a continuous balustrade (rails + balusters) over the central 5 bays, solid parapet only over wings/sides/rear, limestone coping throughout.
2. Re-render from the north-front photo viewpoint for the next judge round; verify entry frontispiece (fluted pilasters, pediment, 10-light double doors, 6-light transom, 'Post Office' lintel, 5 granite steps, iron railings).
3. Shrink/verify rear loading vestibule/platform against evidence — in render it is a large blank brick box dominating the rear; rear sash should be regular, not white-sharded.
4. Tone brick down (render is saturated orange-red); limestone frieze/panels should read as flat stone, not thin diagonal strips; blind brick arches over flanking bays need to read as arches.
5. Fix window panelization shards so 12-over-12 sash read as regular rectangles.

Judge did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop against nomination Section 7 + photos, sculpt.py and
rounds/stage-5.gltf/render.png. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Render artifacts are not geometry and were not scored.

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 4.0 |
| **Mean** | **3.80** |

Verdict: PASS

## Largest remaining discrepancy

The entry still reads as a single dark door panel: the double 10-light doors, 6-light transom and inscribed 'Post Office' lintel are not legibly modelled (the lintel field is a wall-coloured box on the entablature), the brick-filled east side bay is not shown, and the rear loading vestibule remains a comparatively blank box. The alternating brick battlements and limestone balustrades are, however, correct — Section 7 p.7-2 states them explicitly, so round 1's crenellation criticism is withdrawn. The cream wall wash in render.png is a texture/render artifact, not geometry: sculpt.py/glTF wall factor is red brick [0.52,0.31,0.24] with brick texture, scored as such.

Identity flag: confident identity — point-in-footprint, Overture name 'Newcastle Post Office'; anchor unverified only.

Improved vs round 1 (mean 3.20 HELD): front viewpoint, legible balustrade/battlements with rails and balusters, frontispiece/steps/railings, blind arches and shrunk rear vestibule; no regression.

Re-judge did not edit sculpt.py or README.md.
