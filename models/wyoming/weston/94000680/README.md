---
nrhp_ref: '94000680'
name: Wyoming Army National Guard Cavalry Stable
state: wyoming
county: Weston
city: Newcastle
address: 401 Delaware St.
gers_id: 2d8fd9dd-dc30-468b-9531-72cbb610ad81
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.192930575
lat: 43.849703
eave_height_m: 3.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000680.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000680.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000680
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -104.192930575
  lat: 43.849703
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000384481e3570c5ac0bc0befcdcaec45406ddb41365a0c5ac0bc0befcdcaec454067a8401c5a0c5ac0d07f0f5ebbec4540f73deaaf570c5ac005099b4bbbec4540384481e3570c5ac0bc0befcdcaec4540
  bbox:
  - -104.1930061
  - 43.8494658
  - -104.192852
  - 43.8499391
publishable: false
---

# 94000680 - Wyoming Army National Guard Cavalry Stable

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds saved in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round = candidate), `stage-5.gltf` (judge fix round = candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and compared with nomination photos. No generic generator, no photo textures, no Mapillary needed. Index/county README/queue are the coordinator's; not touched. Status: **PENDING-REJUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos. Section 7: Anna Miller Museum building, originally National Guard stable + caretaker residence (1933-36), documented 31.5 ft wide x 168 ft long (9.6x51.2 m), one story, rock-faced native sandstone ashlar, walls ~18 in; parapet/false front on south facade obscures gable; south door with transom, stone/concrete steps, porch roof, one 6-over-1 window each side, quarter-circle ornaments; roofline lower over stables than residence (changes after 25 ft); west side few windows, double barn doors, new museum entrance; east 2 barn-door sets, 3 stationary windows; north tack-room door, covered entry, 7 steps; tan asphalt shingle roof, green exposed eaves on stable. Photos confirm long stone barn form, south parapet+chimney, barn doors, north porch.

## Match decision

Top candidate `1461c782` (33x15 m E-W, unnamed) **rejected**: wrong axis/size for a 168 ft N-S stable. Reassigned to `2d8fd9dd` named 'Anna Miller Museum' — the building's current use per nomination — 52.3 m N-S matching documented 168 ft length. Identity confidence high. Footprint fit concern: footprint width ~11.6 m vs documented 9.6 m (610 vs ~492 m2); model built at documented width centred on footprint axis. Anchor unverified.

## Stages

1. Massing: taller south residence + lower north stable, gables along length, south parapet false front, chimney.
2. Openings/features: south door/windows/porch/steps, west museum entry+barn doors+stable windows, east barn doors+windows, north door/porch/7 steps.
3. Materials/refinement: sandstone ashlar texture, parapet coping, plinth, green eave band on stable, quarter-circle discs, lintels. Render viewed: long low stone stable with parapet front and roof step reads correctly.

## Palette / heights

Native sandstone, tan shingle roof, dark/green trim. Stable eave 3.7 m/ridge 6.0 m, residence eave 4.5 m/ridge 6.9 m, parapet 7.4 m, chimney 7.9 m — photo proportions; plan documented. PENDING-JUDGE, not self-judged.

## Stage 5 fix round (pending-rejudge)

Judge mean 3.00 HELD; largest discrepancy = south false-front
materials/silhouette. Candidate saved as `rounds/stage-5.gltf`;
render.png from the SW/west-side photo viewpoint (render_fit az 120,
elev 10, z-buffered; flat-shaded colours, wall texture averaged --
ashlar coursing is in the glTF stone texture, not visible flat).

- South parapet stepped as photographed: side sections to 6.55 m,
  raised centre to 7.4 m, stone coping on each step; quarter-circle
  ornaments kept legible flanking the door, with rock-faced lintels
  and lugsills on the south windows.
- Stone texture strengthened (ashlar->stone), roof lightened to tan
  shingle; pitch unchanged (photo-checked, ~26 deg).
- Stationary windows reconciled to Section 7: seven total, east 3,
  west 4 (was 5 west), smaller and higher as photographed; west
  barn doors 1 set + museum entry, east 2 sets (unchanged counts).
- Chimneys: residence stone stack enlarged (west photo) and thin
  metal flue added mid-stable (east photo).
- Barn doors remodelled as wooden arched double doors with plank
  stiles/rails (not black slabs); south porch slab+columns removed
  (photos show only the diagonal wooden supports, now modelled).
- Regression/detail check: long-wall bay rhythm regularised, no
  complexity added without evidence. Nothing reverted; no fix skipped.

## Judge reviews

# Judge review — 94000680 Wyoming Army National Guard Cavalry Stable

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 3.5
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 2.5
- Footprint fit: 3.0
- **Mean: 3.00**
- **Verdict: HELD**

## Evidence checked

Section 7 + Photos viewed (west side, east side/north rear, north entry, south front). 31.5x168 ft, one story, rock-faced sandstone, south parapet/false front, roofline step after 25 ft, barn doors, green exposed eaves on stable, tan shingle roof.

## Identity check

Confident identity via reassignment, flagged: top candidate rejected (wrong axis/size); reassigned to footprint named 'Anna Miller Museum' (current use per nomination), 52.3 m N-S matching documented 168 ft. Footprint width ~11.6 m vs documented 31.5 ft/9.6 m — model built at documented width centred on axis, so footprint fit is only partial. Anchor unverified.

## Largest discrepancy

Materials/silhouette of the south false front: parapet reads as a plain slab (photo shows stepped parapet profile) and walls render as flat tan with diagonal panelization, not rock-faced sandstone ashlar in courses — the building's defining material is absent; roof is too dark/steep vs tan asphalt shingle.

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

1. Step the south parapet profile (raised centre) as photographed; keep quarter-circle ornaments legible flanking the door.
2. Ashlar texture must actually read at model scale (rock-faced courses, lintels/lugsills, parapet coping); lighten roof to tan shingle and check pitch against photos.
3. Reconcile stable window counts with Section 7 (seven stationary windows total; east 3) and barn-door sets (west 1 + museum entry, east 2) — model west side has 5 stable windows; verify positions from photos.
4. Chimney position/size: photos show a stack near the residence/parapet and one mid-roof on the west view; model has one small stack near the south end — verify and correct.
5. Barn doors should read as wooden double doors, not black slabs; fix white/black window shards.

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
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

Verdict: HELD

## Largest remaining discrepancy

Materials remain the weak point: the generic stone texture does not read as rock-faced native sandstone ashlar laid in courses — the building's defining material in Section 7 and the south-front photo — and the documented green exposed eaves on the stable are modelled with the brown accent material, not green. The stepped south parapet is now present but its raised centre (7.4 m vs 6.55 m sides) exaggerates the photographed step, and the model is built at documented 9.6 m width inside a ~11.6 m footprint. Render artifacts were not counted as geometry.

Identity flag: confident identity via reassignment to the footprint named 'Anna Miller Museum' (current use in the nomination), length matching documented 168 ft; width/footprint mismatch and unverified anchor flagged.

Improved vs round 1 (mean 3.00 HELD): stepped parapet, quarter-circle ornaments, planked wooden barn doors, correct seven stationary windows (4 west + 3 east), chimney/flue and tan roof; no regression, but materials/footprint keep it below the bar.

Re-judge did not edit sculpt.py or README.md.
