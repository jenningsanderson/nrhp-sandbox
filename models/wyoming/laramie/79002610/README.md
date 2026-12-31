---
nrhp_ref: '79002610'
name: Baxter Ranch Headquarters Buildings
state: wyoming
county: Laramie
city: Cheyenne
address: 912--122 E. 18th St. and 1810--1920 Morris Ave.
gers_id: d8e95e24-50f1-4857-b8d1-f1be17e3b8ce
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: 'barn-outline-core-only: barn candidate 07a5ace0 outline 14.4x6.2
  m vs documented 32x52 ft (9.8x15.8 m) including covered porch and rear shed addition;
  outline appears to be the log core only, modelled to the outline with east porch
  added, not stretched; cabin footprint firm'
footprint_evidence: 'both top candidates named Baxter Ranch Headquarters Buildings:
  cabin d8e95e24-50f1-4857-b8d1-f1be17e3b8ce v2 (OpenStreetMap+Microsoft ML Buildings,
  369.9 m2, height 5.32 m, score 61.8, 3.2 m, name-sim 1.00), outline 25.2x18.2 m
  vs documented 81x58 ft (24.7x17.7 m); barn 07a5ace0-8856-4b9b-9b09-c49b25b7a89d
  v1 (OpenStreetMap, 89.0 m2, score 52.1, 12.9 m, name-sim 1.00) immediately north
  as described, outline 14.4x6.2 m vs documented 32x52 ft incl. porch/shed (see footprint_problem)'
lon: -104.8056147
lat: 41.138777
eave_height_m: 6.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002610.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002610.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002610
sculpt: sculpt.py
anchor:
  lon: -104.8056147
  lat: 41.138777
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 01030000000100000009000000c354e9dd8e335ac0dcee8a85c69144408516235c92335ac0d14c41c8c39144401561794691335ac06e1d77a5c09144408767ae788f335ac002a9030fc29144401c6f3ce98e335ac0cdf79d70c0914440eeae58688c335ac00e3d1867c2914440528836b68d335ac0d05a762dc691444016e016878e335ac0716ce289c5914440c354e9dd8e335ac0dcee8a85c6914440
  bbox:
  - -104.8058741
  - 41.1386853
  - -104.8054448
  - 41.1390454
publishable: false
gers_ids:
- d8e95e24-50f1-4857-b8d1-f1be17e3b8ce
- 07a5ace0-8856-4b9b-9b09-c49b25b7a89d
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
---

# 79002610 - Baxter Ranch Headquarters Buildings

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5, sha256-verified (stage-5 note below)). Rendered with `pipeline/manual/render_fit.py` (render.png, SE/south+east with barn behind; render-ne.png, NE/east ends of cabin and barn) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 and continuation sheet read, photos viewed (main log building looking NW, west along 18th St from its porch, barn at 1808 Morrie Ave looking W and along its south side; interiors not modelled). Two contributing buildings c.1885, moved to Cheyenne c.1904 log by log. Cabin: two-story log structure facing south, French Colonial influence, high-hipped roof with projecting gables, ten-foot veranda along the east and south street sides, two bedrooms extending into the veranda roof as large hipped gables; approx 81x58 ft including 1904 clapboard rear additions; 9-inch brown-painted logs, white trim, black screens, black-painted cedar-shingle hip roof; square sliding-sash 8-pane windows in the log portion, rectangular 4-lite in additions, stone basement walls. Barn north of the cabin facing east: rectangular two-story log building 32x52 ft including attached covered porch and rear shed addition, Swedish gambrel roof, black roof shingles, green shingles on east/west second-story faces, white trim, rectangular sliding-sash two-lite windows.

## Match decision / footprintProblem evidence

Both identities firm by shared name, distance and described relative position (barn immediately north of cabin). Cabin outline matches documented dimensions closely. Barn outline (14.4x6.2 m) is materially narrower/shorter than the documented 32x52 ft overall including porch and rear shed -- checked against the matches file: it is the named barn candidate and no larger barn footprint is offered, so it is treated as the log core, modelled to the outline with the east covered porch added and the shortfall recorded rather than stretched. Anchor is the cabin footprint ring vertex-mean, unverified; both footprints embedded in FOOTPRINTS.

## Stages

1 Massing: cabin log core plus west/rear additions, wraparound south+east veranda decks and shed roofs to the outline, high hip roofs with projecting south/east bedroom gables; barn log core with custom Swedish gambrel roof, accent gambrel end walls and east covered porch. 2 Openings/features: square sash cabin windows and veranda doors, bedroom-gable windows, veranda columns, addition windows all round, barn east door/upper windows, south/north sash windows, south dormer, porch posts. 3 Materials: log coursing lines, stone foundation bands, white corner trim, veranda rails/steps, chimneys. Renders viewed: veranda wrap, projecting gables and gambrel barn read against the nomination photos.

## Palette / heights

Brown painted logs (clapboard texture for log courses), near-black shingle roofs, white trim, dark glazing accent; barn gambrel ends in dark accent abstracting the green shingles. Cabin eave 6.0 m, ridge 9.4 m; barn gambrel ridge 7.8 m, from photos.

## Gaps / unmodelled complex members

Barn modelled to its core outline, narrower than the documented overall 32x52 ft (porch/shed included in that figure; rear shed not separately modelled). Green barn end shingles abstracted in the dark accent material. Fences/decks/landscaping are site features, not modelled. No Mapillary needed; NPS photos sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 HELD review (mean 3.00, footprintProblem
too-small), judged `rounds/stage-1..3.gltf` and `JUDGE.md` preserved
byte-for-byte; the script now builds only the stage-5 candidate.
FOOTPRINTS and anchor unchanged; the barn core outline is not
stretched and no footprint/GERS is claimed for additions.

- Barn extent resolved explicitly: documented east covered porch
  plus rear shed addition (kitchens/pantries) modelled around the
  core outline, shed on the north/rear side (south-side photo shows
  none there), bringing overall width from the 6.2 m core to ~9.7 m
  (documented 32 ft) and overall length with porch to ~16.2 m
  (documented 52 ft = 15.8 m). Shed placement is inferred from the
  documented overall dimensions and flagged as such;
  footprintProblem too-small stands for the coordinator/index.
- Swedish gambrel profile kept legible with green east/west
  second-story end shingles now actually green against the black
  roof shingles, white trim, two-lite sash rhythm south/north and
  on the shed.
- Cabin east bedroom gable rebuilt as a large hipped gable with a
  real ridge matching the south one (no longer a conical turret);
  east+south ten-foot veranda strengthened (thicker columns, beams,
  skirting, rails); 1904 clapboard rear additions distinguished
  pale/fine-coursed from the brown log core, with their rectangular
  windows; stone basement bands and log-cornering suggestion added;
  square cabin sash windows regularised.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`4fcbca0e26fd42cd8f8704fdf77bbc889bea554fc0682e62d9ff6eb72aa33d3f`,
4,792 triangles); clean rerun reproduces it. `render.png` (az 45)
and `render-ne.png` (az -45) viewed against the nomination photos:
veranda wrap, projecting hipped gables, green gambrel barn end with
porch and rear shed read as documented. Status remains held pending
independent re-judge; front matter above is the stage-3 record for
the coordinator to update.

## Judge reviews

# Judge review — 79002610 Baxter Ranch Headquarters Buildings

Independent stage-3 judge: a separate agent who did not sculpt this model, judging very critically per repo SKILL.md against nomination Section 7 + photos (shared NPS cache) and render.png/render-ne.png. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. HELD ships with quality noted; it is not withheld. Verified candidate.gltf is byte-identical to rounds/stage-3.gltf (md5 61518eb356aaf5a14289863fd90cc4d2).

## Scores (0-5)
- Massing/roof: 3.0
- Openings/bays: 3.0
- Features: 3.0
- Materials/color: 3.5
- Footprint fit: 2.5
- **Mean: 3.00**
- **Verdict: HELD**
- **footprintProblem: too-small**

## Identity / footprint
Both identities firm by shared name, distance and described position (barn north of cabin, facing east). Cabin outline 25.2x18.2 m vs documented 81x58 ft is close. The barn outline 14.4x6.2 m is materially narrower/shorter than documented 32x52 ft including attached covered porch and rear shed addition; it appears to be the log core only, modelled to outline with east porch added and rear shed not separately modelled. A partial/provisional component cannot pass on the cabin alone, hence footprint fit 2.5 and footprintProblem too-small. Anchor (cabin vertex-mean) unverified.

## Evidence checked
Section 7: two contributing buildings c.1885 moved c.1904. Cabin two-story log, French Colonial influence, high-hipped roof with projecting gables, ten-foot veranda along east and south street sides, two bedrooms extending into veranda roof as large hipped gables, approx 81x58 ft including 1904 clapboard rear additions, brown-painted 9-inch logs, white trim, black screens, black cedar-shingle hip roof, square 8-pane sliding-sash windows in log portion, rectangular 4-lite in additions, stone basement. Barn north facing east, rectangular two-story log 32x52 ft including covered porch and rear shed, Swedish gambrel roof, black roof shingles, green shingles on east/west second-story faces, white trim, rectangular two-lite sliding-sash windows. Photos: main log building, west along 18th St from porch, barn looking W and along south side.

Render credits: brown log coursing, near-black roofs, white trim, wraparound veranda suggestion, projecting bedroom gables, gambrel barn present north with east porch.

## Largest discrepancy
The barn is a narrow core whose gambrel reads as a steep near-black gable with dark (not green) end shingles and no rear shed, so the documented 32x52 ft overall building is not represented; on the cabin, the east bedroom gable reads as a small conical turret and the rear additions read as a dominant two-story log block, while the east veranda roof/columns are weak in render.png. The complex is identifiable but not yet faithful in massing.

## Stage-5 fixes
1. Resolve barn extent: model documented porch + rear shed addition explicitly around the core outline (without stretching the core) or keep footprintProblem too-small flagged in index with the shortfall dimensioned; do not claim the core outline is the whole barn.
2. Make Swedish gambrel profile and green east/west second-story shingles legible against black roof shingles; white trim and two-lite sash rhythm on south/north.
3. Cabin: replace turret-like east gable with a large hipped bedroom gable matching the south one, strengthen east+south ten-foot veranda (roof, columns, rails) and distinguish clapboard rear additions from log core (material, 4-lite windows).
4. Stone basement bands and log cornering suggestion; regularise square 8-pane cabin windows, no irregular openings.

Judge wrote JUDGE.md only; sculpt.py/README/index untouched.

---

## Independent stage-5 re-judge (2026-12-31)

Independent judge (session b69e1ac4-1bfc-48bb-a592-915f8a82cf28); did not sculpt or fix this model. Read repo SKILL.md/README, building README/JUDGE, nomination Section 7 and photos in the shared NPS cache, and viewed render.png/render-ne.png against them. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (sha256 4fcbca0e26fd42cd8f8704fdf77bbc889bea554fc0682e62d9ff6eb72aa33d3f). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. HELD ships with quality noted; it is not withheld.

### Scores (0-5)
- Massing/roof: 3.5 — cabin high-hipped roof, projecting hipped bedroom gables (east no longer a conical turret), east+south ten-foot veranda wrap, barn Swedish gambrel with east porch and rear shed bringing overall extent to ~9.7x16.2 m vs documented 32x52 ft; pale rear additions still read as a dominant block in render.png.
- Openings/bays: 3.5 — regular square cabin sash, rectangular addition windows, barn two-lite rhythm; ground floor under veranda dark/obscured.
- Features: 3.5 — veranda columns/beams/rails/skirting, stone basement bands, log-cornering suggestion, green barn end shingles now legible.
- Materials/color: 3.5 — brown log core vs pale fine-coursed clapboard additions, black roofs, white trim, green barn ends as documented; green-tinted glass is an odd accent.
- Footprint fit: 2.5 — cabin outline 25.2x18.2 m vs 81x58 ft firm and both identities named, but barn outline 14.4x6.2 m is the log core only; porch/shed extent is modelled around it with shed placement inferred from documented dimensions, no footprint/GERS claimed for additions. Anchor unverified.
- **Mean: 3.30**
- **Verdict: HELD** — footprint fit < 3 (and mean < 3.5), despite stage-5 improvement from 3.00.
- **footprintProblem: too-small** (stands)

### Largest remaining discrepancy
The barn's documented overall extent rests on an inferred shed placement around a too-small core outline, so the complex cannot pass on the cabin alone. Secondary: rear clapboard additions dominate the cabin massing in render.png vs the log/veranda emphasis in photos.

### Next fixes
1. Resolve barn porch/shed footprint from a defensible source (latest Overture re-check, not Overpass) or keep too-small flagged with the shortfall dimensioned; do not claim the core outline is the whole barn.
2. Subordinate rear additions (height/roof junction) to the log core and veranda as photographed.
3. Neutralise glass tint; keep square sash regular (regression pass: no irregular openings, no turret regression).

Judge appended JUDGE.md only; sculpt.py/README/index untouched.
