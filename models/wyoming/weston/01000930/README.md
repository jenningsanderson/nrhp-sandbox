---
nrhp_ref: 01000930
name: Weston County Courthouse
state: wyoming
county: Weston
city: Newcastle
address: 1 West Main
gers_id: fd827add-04d5-4d84-bb7c-b1bfdf573f59
status: finished
lon: -104.20251810769231
lat: 43.85589882307693
eave_height_m: 9.0
total_height_m: 15.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000930.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000930.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000930
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.20251810769231
  lat: 43.85589882307693
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000d000000fa6761aaf40c5ac08541994693ed4540cda2c1b7fa0c5ac0054713398eed4540c82d41a1f90c5ac0a1a17f828bed4540a55afa86f80c5ac000ec376e8ced4540fed30d14f80c5ac0bfba2a508bed45408e38094af60c5ac0dcfbafce8ced45404da83baaf50c5ac01ec3633f8bed45407d602239f40c5ac0112917748ced45405987a3abf40c5ac0be9a4d918ded4540ee601ff8f30c5ac0cf8f75278eed45404df38e53f40c5ac087dd770c8fed45404895174ff30c5ac01cb1bbe58fed4540fa6761aaf40c5ac08541994693ed4540
  bbox:
  - -104.2028026
  - 43.855812
  - -104.2023504
  - 43.856057
publishable: true
held_reason: null
---

# 01000930 - Weston County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate), `stage-5.gltf` (judge fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** (sculptor did not
judge own work).

## Evidence

- 1910-11 two-story Classical Revival/Beaux Arts courthouse facing south (SE in footprint frame), raised rusticated sandstone basement, sandstone first story, brick second story separated by projecting stone beltcourse, large sandstone quoins, two-story projecting pavilion with paired colossal Ionic columns, full entablature and dentilled pediment, blindfolded Justice statue on pediment ridge, four metal globes on parapet, fourteen steps to double-door entry in two-story sandstone voussoir arch, round-arched first-story and flat sandstone-arched second-story windows on three sides, octagonal cupola with patterned metal (domed) roof, 1953 three-story war memorial wing recessed on west (sandstone two floors, brick third).
- Photo: Nomination Photos PDF viewed (front+side looking west at SE front/NE side): stone lower story, brick upper, columned pedimented pavilion, large domed octagonal cupola, statue, raised basement steps.
- Evidence quality: digitized Text + Photos.

## Match decision

Top candidates 78920c5e/c026a6bc (164/148 m2, 6 m from NRHP point) REJECTED as too small for a two-story courthouse+memorial wing and unnamed. Reassigned to fd827add named exactly 'Weston County Courthouse' v2, 203 m south: 534 m2, in 30-degree frame perfectly rectilinear main block 28.0 x 16.6 m + south pavilion projection + west memorial wing, matching Section 7 plan. NRHP locator point is misplaced north. footprintProblem: Overture height 6.51 m understates cupola building; anchor unverified.

## Stages

1. Massing: principal volumes/roof forms rooted in the Overture footprint (see sculpt.py Stage 1).
2. Openings/features: documented bays, doors, windows and identity features (Stage 2).
3. Materials/refinement: bands, trim, steps, chimneys/porches and palette (Stage 3 = candidate).

## Palette / heights

Rusticated sandstone basement/first story, red brick second story (accent material), cream stone trim/columns/cupola drum, gray patterned metal dome. Eave 9.0 m, cupola 15.6 m.

## Gaps / held concerns

- Anchor unverified (footprint ring vertex-mean); see match decision for footprint-fit evidence and any footprintProblem for the coordinator's index.
- Detail beyond the evidence above is approximated at model scale; judge to assess.

## Stage 5 fix round (pending-rejudge)

Judge (stage 4) mean 3.10 HELD; largest discrepancy = cupola/pavilion
silhouette. Fixes folded into `sculpt.py`; candidate saved as
`rounds/stage-5.gltf`; render.png re-rendered from the SE-front/NE-side
photo viewpoint (`pipeline/manual/render_fit.py`, az 40, elev 12;
z-buffered, so the stage-3 painter-sort window shards/diagonal
panelization do not appear -- geometry openings were regular).
Note render_fit shades flat material colours and averages the wall
texture, so stone reads greyer than the glTF palette.

- Cupola rebuilt: stepped plinth, narrower/taller octagonal drum
  (r 2.9, 10.3-12.55 m) with alternating round-arched openings and
  blind panels, domed cap of four stacked octagonal frustums (not a
  cone), ball finial; total height 15.9 m.
- Pediment now stone/trim slopes + tympanum with dentil band;
  columns thickened (r 0.43) with capitals/bases; Justice remodelled
  as a figure (tapered robe, torso, head, outstretched arm/scales);
  parapet globes are spheres on pedestals; quoins are alternating blocks.
- Basement windows added (south+east); east secondary entrance added
  (voussoir arch, door, fanlight disc, steps); memorial wing lowered
  (brick third floor tops at 8.9 m, below main eave) with canopy,
  three memorial plaques and basement entry on its recessed south face.
- Roof slab lightened, brick desaturated, stone texture strengthened.
- Regression/detail check vs stage 3: bay rhythm/opening regularity
  unchanged (same window positions/sizes); silhouette details checked
  against Section 7/photos (statue, globes, cupola panels, dentils).
  Nothing reverted; no judge fix skipped.

## Judge reviews

# Judge review — 01000930 Weston County Courthouse

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 3.0
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 3.0
- Footprint fit: 3.5
- **Mean: 3.10**
- **Verdict: HELD**

## Evidence checked

Section 7 + Photos viewed (front/SE, side/NE). Flat-roofed rectangular block, rusticated sandstone basement + first story, brick second story, beltcourse, quoins, projecting pavilion, Justice statue, four globes, 14 steps, octagonal cupola, 1953 west memorial wing — all nominally present in code, but see silhouette criticism.

## Identity check

Confident identity, reassignment flagged: footprint is named exactly 'Weston County Courthouse' and its rectilinear main block + south pavilion + west wing matches Section 7, but it was reassigned 203 m from the (apparently misplaced) NRHP locator point and the anchor is unverified. Not assumptive as to which building; provisional as to anchor.

## Largest discrepancy

Cupola/pavilion silhouette: the octagonal drum + patterned-metal dome reads in render.png as a low, wide pyramid sitting on a dark roof slab, not the tall domed cupola in the photos; likewise the pediment is a dark gable roof and the paired Ionic columns are thin sticks, so the building's two identity features are the weakest parts.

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

1. Raise/narrow the cupola: taller drum with alternating round-arched openings/blind panels, a genuinely domed (not conical-pyramidal) cap, and a finial; check total height against photo proportions.
2. Make the pediment stone/trim-coloured with entablature + dentil band, thicken columns and give them capitals/bases; statue should read as a figure, not a cylinder+cone, and parapet globes should be spheres, not cylinders.
3. Add basement windows and the east secondary entrance (13 steps, voussoir arch, fanlight); reduce memorial-wing height so it reads recessed/subordinate and add its canopy + memorial plaques.
4. Fix window rendering: openings show white triangular shards/diagonal panelization instead of regular arched/rectangular sash — a regression/detail defect (see below).
5. Lighten roof slab (flat roof behind parapet, not a dark pitched-looking mass) and tone brick down from saturated red.

Judge did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop against nomination Section 7 + photos, sculpt.py and
rounds/stage-5.gltf/render.png. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Render artifacts are not geometry and were not scored.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 4.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.60** |

Verdict: PASS

## Largest remaining discrepancy

The flat roof still reads as a broad slab/lid overhanging the parapet rather than a roof set behind it, and the cupola, though now genuinely domed and taller, remains squat and wide with boxy drum panels instead of round-arched openings alternating with blind panels as Section 7 describes. The east secondary entrance also overlaps an east-side window bay, and the memorial wing at 8.9 m is barely subordinate to the 9.0 m main eave. Render panelization/texture wash was not counted as geometry; materials were scored from sculpt.py/glTF factors (sandstone, brick accent, cream trim, gray dome).

Identity flag: confident building identity via exact-name reassignment 203 m from the misplaced NRHP locator point; anchor unverified (provisional anchor only).

Improved vs round 1 (mean 3.10 HELD): cupola/pediment/columns/statue/globes, basement windows, east entrance, memorial canopy/plaques and recessed wing all materially better; no regression found.

Re-judge did not edit sculpt.py or README.md.
