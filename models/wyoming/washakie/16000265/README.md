---
nrhp_ref: '16000265'
name: Parks, Emerson, House
state: wyoming
county: Washakie
city: Ten Sleep
address: 504 2nd St.
gers_id: 0a021bbf-5e26-4cde-9f42-7df62024ceb0
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; oversize L footprint vs documented house; placement provisional
lon: -107.44392532857144
lat: 44.03365541428571
eave_height_m: 5.7
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000265.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000265.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000265
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; oversize L footprint vs documented house; placement provisional
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -107.44392532857144
  lat: 44.03365541428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000a0ba5e3f69dc5ac0d7c79e9850044640175b52ff6adc5ac0728c648f5004464088a06af46adc5ac03e43931f4c044640c50c439a67dc5ac0df3a5a304c044640a1a98da067dc5ac01f662fdb4e044640b8fc2c3b69dc5ac04feacbd24e044640a0ba5e3f69dc5ac0d7c79e9850044640
  bbox:
  - -107.4440306
  - 44.0335731
  - -107.4438234
  - 44.0337096
publishable: false
---

# 16000265 - Parks, Emerson, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-REJUDGE** after stage-5 fix round (see below).

## Evidence (Section 7 read; photos in Text PDF viewed)

- Photos PDF is a 1,965-byte placeholder (not digitized separately); the
  digitized Text PDF embeds colour photos (pp.25-27) which were viewed.
- Section 7: 1929 two-storey 'D'-log main block **18'-10" x 32'**
  (5.7 x 9.8 m), butt-and-pass corners, stone foundation, hipped roof with
  wide eaves/exposed rafter tails, asphalt shingles (orig. wood), facade
  west with entry south of centre flanked by 1/1 windows and three varied
  upper windows; south entry + paired 3/1 windows; east three upper windows,
  paired lower, hipped dormer, large stone chimney on south half; north two
  horizontal sliders per floor; one-storey frame flushboard addition from
  the SE corner, EW-axis gable, screened porch at its SE corner, attic door
  in gable; openings boarded in 2016 (pale boards in photos).

## Match decision

Point-in candidate `0a021bbf` (199.8 m2 L, score 107.1) **accepted**: Overture
name is exactly 'Emerson Parks House'. Footprint fit concern: the L legs
(16.6 x 15.1 m bbox) are oversize against the documented 5.7 x 9.8 m main
block plus addition (~110 m2 modelled), so the model is rooted inside the L
at documented size with the addition to the south/east; anchor unverified.
Coordinator: record as footprintProblem (oversize L) in index if applicable.

## Stages

1. Massing: documented-size log main block, wide-eave hip roof, 1-storey
   gabled addition, stone chimney at junction.
2. Openings/features: Section 7 fenestration per elevation (boarded pale),
   east dormer, addition windows, screened-porch door.
3. Materials/refinement: stone foundation bands, rafter-tail brackets,
   butt-and-pass corner blocks, small NW brick chimney. Candidate = stage 3.

## Palette / heights

Brown horizontal log walls (clapboard texture as log-course proxy), brown
shingle roofs, pale boarded openings, grey stone chimney/foundation.
Main eave 5.7 m, hip ridge 7.5 m, chimney 8.2 m; addition eave 2.9 m,
ridge 4.3 m.

## Gaps

- Footprint oversize (above); addition exact dimensions not documented.
- Boarded openings modelled pale as photographed 2016, not original glazing.

## Stage 5 — fix round (2026-12-30, pending-rejudge)

Judge stage 4: mean 2.60 HELD (massing 3.0, openings 3.0, features 2.5,
materials 2.5, footprint fit 2.0); largest discrepancy footprint fit.
Changes, largest first: (1) footprint placement documented precisely in
sculpt.py (main NW leg west/north edges align footprint/eave, addition SE
leg south edge aligns; SW quadrant + east strip of the L unexplained by
Section 7, likely merged roof/deck trace — footprintProblem for index,
model NOT stretched to fill the L, anchor unverified); (2) addition south
elevation reduced to ONE centred window, west fixed window added, east
two windows north of porch, attic door in east gable, and SE screened
porch modelled as a screened volume (posts, screen panels, skirt/frieze,
screen door) under the addition gable; (3) stone chimney rebuilt broad
and shouldered (1.7 m base -> 1.4 m -> 1.1 m stack, differing top courses,
8.0 m cap) instead of thin tower; (4) horizontal D-log course bands on
main block only (flushboard addition has none), alternating butt-and-pass
log ends at corners, boarded openings pale/regular incl. doors; (5) east
dormer rebuilt hipped with rafter-end brackets, rafter tails W/E/S.
Render: z-buffer render from SW (west facade + south, photo viewpoint);
the earlier diagonal panel lines / triangular shards in openings were
painter-sort artefacts of the flat renderer, not geometry — openings are
regular rectangles in the model. Skipped: checking latest Overture for a
corrected/split footprint (coordinator/index task; no footprint change
made here), exact addition dimensions (not documented). Candidate =
stage 5 (`rounds/stage-5.gltf`), status **pending-rejudge**.

## Judge reviews

# Judge review — 16000265 Parks, Emerson, House

Independent judge: a separate agent who did not sculpt this model (not the
sculptor, not a same-agent second pass), judging very critically per repo
SKILL.md judge loop against nomination Section 7 + photos and render.png.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

- Massing/roof: 3.0
- Openings/bays: 3.0
- Features: 2.5
- Materials/color: 2.5
- Footprint fit: 2.0
- **Mean: 2.60**
- **Verdict: HELD**

## Evidence checked

Section 7 + colour photos embedded in Text PDF viewed (west facade, south/east, north/west exteriors; interiors not scored). 1929 two-storey 'D'-log main 18'-10"x32', butt-and-pass corners, stone foundation, wide-eave hip roof, one-storey frame addition SE with EW gable + screened porch, east dormer, large stone chimney, boarded openings.

## Identity check

Confident identity (Overture name exactly 'Emerson Parks House', point-in), but footprint fit poor and flagged: Overture L is 199.8 m2 with 16.6x15.1 m bbox vs documented 5.7x9.8 m main block + addition (~110 m2 modelled); model is rooted at documented size inside the oversize L, so placement/anchor within the footprint is unverified/provisional even though identity is not.

## Largest discrepancy

Footprint fit (2.0): model occupies only about half the matched L footprint, so on the map it will not fill/root in its footprint; combined with an oversize thin stone chimney and a long blank addition, the render reads as a tall brown block + shed rather than the low log house + frame addition in the photos.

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

1. Resolve footprint: check latest Overture for a corrected/split footprint, or document precisely where the documented-size model sits within the L (survey/photo corners) and flag footprintProblem in index; do not stretch the house to fill the L.
2. Addition: verify dimensions (model 8.5x4.8 m) against photos/Section 7; south elevation has ONE centred window (model has three on the south face) and the SE screened porch must be modelled as a porch, not just a screen door; attic gable door missing.
3. Stone chimney: broaden/shoulder it and lower its visual dominance (photo: large but squat, on south half of east elevation, top courses differing); small NW brick chimney is correct to include.
4. Log walls must read as horizontal 'D'-log courses with butt-and-pass corners; addition flushboard should differ from log. Boarded openings pale and regular — fix white triangular shards.
5. East hipped dormer with exposed rafter ends and wide eaves/rafter tails need to be legible; render from west-facade photo viewpoint next round.

Judge did not edit sculpt.py or README.md.

## Re-judge (stage 5)

Independent re-judge (not the sculptor/fixer), very critical, per SKILL.md
judge loop. Section 7 read; colour photos in Text PDF and render.png viewed;
sculpt.py inspected for hidden elevations. Render artefacts discounted —
only geometry scored. Candidate = rounds/stage-5.gltf (hash-verified).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 2.0 |
| Mean | 3.00 |

Verdict: HELD

Identity flag: STRONG identity (exact Overture name 'Emerson Parks House',
point-in) — footprint/anchor flag separate: oversize 199.8 m2 L, anchor
unverified, footprintProblem stands.

Improved/regressed: IMPROVED vs stage 4 (2.60 -> 3.00), no regression.
Addition south elevation now one centred window, screened porch is a volume
with screen panels/door, attic gable door and east windows present in code,
stone chimney broad/shouldered, D-log courses on main block only with
butt-and-pass corners, boarded openings regular pale rectangles. Still
crude: chimney top courses/cap read as an oversize pale slab, NW brick
chimney renders grey with a slab cap, east hipped dormer is a small pyramid
barely legible behind the ridge, rafter tails read as white dots, paired
windows are single pale slabs with no pairing, and the flushboard addition
is the same dark brown as the log block so the two wall systems barely
differ in the render.

## Largest remaining discrepancy

Footprint fit (2.0) is unchanged in substance: documenting where the
documented-size model sits inside the L does not make it fill/root in that
footprint — the SW quadrant and east strip of the 199.8 m2 L remain empty,
so on the map the house will occupy only about half its matched footprint
with an unverified anchor. Until a corrected/split footprint is found in
latest Overture (or the placement is verified against survey/photo corners
and the footprintProblem formally recorded in the index), this cannot pass
however good the house itself becomes; do not stretch the house to fill
the L. Next fixes after that: shrink/pale-down the chimney cap and NW
chimney, make the dormer and screened porch legible, split paired windows,
and differentiate flushboard addition from log walls.
