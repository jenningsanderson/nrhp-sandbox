---
nrhp_ref: '82000593'
name: Appleton House No. 13
state: montana
county: Lewis and Clark
city: Helena
address: 2200 Cannon
gers_id: 4be19ac7-b0fa-476a-8d40-9d6b9a27ad06
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/82000593/JUDGE.md
lon: -112.0694712
lat: 46.606461939999996
eave_height_m: 6.02
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000593.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000593.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000593
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/82000593/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0694712
  lat: 46.606461939999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000008368ad6873045cc03d505daf9f4d474037eb426271045cc0675f79909e4d47407365506d70045cc0a13da8d5a14d4740bfe2ba7372045cc0772e8cf4a24d47408368ad6873045cc03d505daf9f4d4740
  bbox:
  - -112.069544
  - 46.6064015
  - -112.069362
  - 46.6065355
  index_anchor_offset_m: 1.57
---

# 82000593 — Appleton House No. 13 (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/82000593.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "two and one half story Shingle Style residence"
- "principal facades of the house face south and east"
- "foundation is granite and encloses a full basement"
- "southwest corner incorporates a rounded bay with three equally sized windows"
- "Atop this corner turrett is a balcony"
- "Three sided champhered bays project from the east and west walls"
- "square, second story dormer projects from the roof above the front porch"
- "Three gabled dormers project from just below the apex of the roof"
- "engaged front porch is tucked nine feet under the body of the house"
- "Three short brick chimneys"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/82000593 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000593.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000593.pdf

## Materials / palette

Staggerbutt wood shingles (clapboard texture, brown-grey), granite foundation/columns (trim), asphalt-shingle sweeping roof, art glass as dark accent. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 7.1 m, total 11.3 m.
Porch eave 4.35/north eave 7.1/ridge 11.3 by stories+photo; Overture 6.02m is neither, flagged.

## Anchor

GERS `4be19ac7-b0fa-476a-8d40-9d6b9a27ad06`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0694712, 46.6064619 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at -21.8° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 2.5-story block, SW rounded turret-bay cylinder, east/west chamfered bay prisms, steep gable roof sweeping south over porch.
2. **Iteration 2** (`iteration-2.png`): Openings/features: double doors + transom, porch granite columns, bay windows, square porch dormer, three apex gabled dormers, plate-glass window.
3. **Iteration 3** (`iteration-3.png`): Refinement: turret/dormer balcony rails, beltlines, three brick chimneys (west double-stack), rear porch, balustrades.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Footprint rectangle has no turret/bays/porches; sculpted proud, flagged.
- Art-glass transoms and curved east-bay wall simplified to flat accent/balustrade.
- North/rear fenestration partly inferred.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Round 5 (fix loop, stage 5)

Applied JUDGE held reasons non-additively (stage 5 in `sculpt.py`,
`iteration-5.png`, `candidate.gltf` = stage 5; stages 1–4 preserved,
stage-4 additions suppressed at stage 5 so nothing is duplicated):
sweeping south roof re-pitched to meet the main eave at the 2nd/3rd
beltline (7.35 m, was 8.6 m burying dormers); three gabled dormers
re-placed just below the apex with sills at the main-roof surface and
cheeks running upslope to near the ridge, tall windows fully proud;
square porch dormer re-placed flush/proud through the sweeping slope
with its balcony atop it; chimneys replaced with three short brick
stacks (west double-stack straddling the ridge, two singles, tops
~0.25 m over local roof) with thin cylindrical metal extensions, per
"three short brick chimneys with cylindrical metal extensions".
Main-roof slopes are triangulated in strips (same planes) so painter
renders sort dormers against the roof locally. Same-agent fix loop;
independent re-judge pending — no pass claimed here.

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Wall `baseColorFactor` set at stage 6 (was beige in preview), E/W windows re-placed proud, turret-bay windows, stone ground-floor cap band. `iteration-6.png` two-panel standard+opposite. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: staggerbutt shingle courses all
faces; south double doors, art-glass transom and plate glass re-placed
proud; granite porch columns as square piers with capitals + porch beam;
east windows proud both floors; turret-bay windows on S/SW/W faces both
floors; balcony deck shrunk (r1.85→1.62) and roof-toned at stage 7 (was
oversize pale UFO disc), rail re-set. `candidate.gltf` = stage 7
(2,508 tris); `iteration-7.png` two-panel standard+opposite. No
self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest remaining fix (strengthen principal-facade door/transom/plate-glass read and porch beam/columns at map scale; principal facades largely blank brown, porch hierarchy weak) addressed: principal facade re-glazed solid/proud — double doors, art-glass transom and plate glass with trim stiles, mullions and surrounds; porch hierarchy strengthened with a deep beam/fascia, enlarged granite piers with capitals/bases, deck edge and steps; facades given a solid stone ground floor, staggerbutt shingle courses, beltlines and sash windows proud on east/west/turret both floors; roof lightened weathered with ridge cap. Footprint simplification (bays/porch proud) remains flagged. `iteration-8.png` two-panel standard + principal south-porch azimuth. `candidate.gltf` = stage 8 (3,696 tris, 540,769 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# JUDGE — 82000593 Appleton House No. 13 (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3/2.5/2.5/3.5/3 = 2.90
- Largest fix (stage 4): Re-placed 3 gabled dormers + square porch dormer proud on south slope (stage-3 dormers sat north of ridge, buried); south windows proud.
- Final scores: 3/3/3/3.5/3 = 3.10
- Verdict: **HELD** — held reason: mean 3.10 < 3.5 after stage-4 fix; three gabled dormers still largely buried in sweeping south roof and chimneys oversized/tall vs 'three short brick chimneys' - needs non-additive roof/dormer/chimney rework
- Footprint: IoU 0.74, coverage 1.00, bays/porch proud over 43 m2 (plain-rectangle footprint) (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Shingle 2.5-story, rounded SW bay/balcony, chamfered bays, engaged porch present; dormer/balcony detail weak in render.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/82000593 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000593.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000593.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
- Stage-5 fix (fix-loop sculptor, same-agent, not a re-judge): non-additive roof/dormer/chimney rework as held reason required — sweeping slope re-pitched to main eave, 3 gabled dormers proud just below apex, square porch dormer + balcony proud, 3 short brick chimneys (west double-stack on ridge) with cylindrical metal extensions; duplicate stage-2/4 dormers and tall stage-3 chimneys suppressed at stage 5. `iteration-5.png` rendered, `candidate.gltf` = stage 5 (1,532 tris). Verdict above stands until independent re-judge.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.5 / 3.5 / 3.0 (mean 3.30)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Dormers proud below apex and short chimneys fixed; visible openings sparse and wall identity beige in preview.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint 3.0 | Massing 3.0 | Roof 3.0 | Facade 2.5 | Identity 3.0 | Mean 2.900

SW turret-bay with balcony disc, chamfered side bays, sweeping south roof and
three apex dormers are present, but principal S/E facades are largely blank brown:
double doors/art-glass transom and porch granite columns do not read, turret
windows weak, balcony disc oversize/UFO-like. Shingle brown + pale granite ground
band give partial identity.

Footprint verification: Registry WKB: 121 m2 rotated rectangle (bbox 13.9x14.8 m), verified anchor;
main block fits it, turret/bays/porch proud max 1.9 m as flagged. No
impossibility claim; proud features are the documented simplification.

**Verdict: HELD**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 041bf97e965db0e7b8c45feffa80db64807ba99276777dc455a7c2b095e0c901.

Scores F/M/O/D: 3.0 / 3.5 / 3.0 / 3.0 = 3.125

Staggerbutt courses, turret windows both floors, granite piers and shrunk roof-toned balcony disc all read better; south doors/transom present but small/shard-like, principal facades still largely blank brown, porch hierarchy weak in left panel. Main block fits registry rectangle, turret/bays/porch proud as flagged.

Largest remaining fix: Strengthen principal-facade door/transom/plate-glass read and porch beam/columns at map scale.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `70496855dacd6bc071c13670bcb1cf696cad78107cb16a5403cd388a3734e283`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.0, materials 3.0, footprintFit 3.0, mean 3.10
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Rounded turret/balcony, dormers and south porch hierarchy read better in principal panel, but principal facades remain largely blank brown under a dominant steep roof, door/transom/plate-glass are small and shard-like, and staggerbutt shingle identity is weak at map scale.
- Impossible / missing evidence: Footprint rectangle has no turret/bays/porches — sculpted proud as flagged; north/rear fenestration partly inferred. Failure is mean.
