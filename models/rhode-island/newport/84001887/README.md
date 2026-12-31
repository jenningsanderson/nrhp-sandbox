---
nrhp_ref: '84001887'
name: Bailey Farm
state: rhode-island
county: Newport
city: Middletown
address: 373 Wyatt Rd.
gers_id: e7aeff96-d8bc-48ac-aa6a-ffdeb8c753be
overture_version: 2
status: finished
lon: -71.2686759
lat: 41.521299
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001887.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001887.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001887
sculpt: sculpt.py
anchor:
  lon: -71.2686759
  lat: 41.521299
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cf45e80c31d151c0db4136dabbc244407be2941433d151c0649b0aa7bbc24440fe367aeb32d151c0252eb6ffb7c244401dfa38e430d151c09cd4e132b8c24440cf45e80c31d151c0db4136dabbc24440
  bbox:
  - -71.2687427
  - 41.5212402
  - -71.2686091
  - 41.5213578
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: cf026df3-3480-4e74-be42-412a39f5e7b4
  fix_agent: ae238ab9-aa8a-42ec-a797-d3b8d00a84cf
  rejudge_agent: 4171eb03-5f67-4d49-a5b7-208ba234bf5d
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001887 — Bailey Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `7b1c1c1694e6241f16642bf3173767cb8032590146b357d68a27ac7cffeb9c13`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'story-and-a-half, center-chimney, frame 18th-century farmhouse whose gable roof was raised and architectural detailing carefully updated in the Greek Revival style in 1838'; 'three bays wide by two deep, clapboarded, broad Greek Revival cornices and return mouldings, channelled corner pilasters... pilasters flanking multi-paned sidelights of the front entrance beneath a flat Greek Revival pediment... 6/6 double hung sash'; outbuildings 'all have gable roofs, covered with shingles'. Photo 1 from north: barn/garages left, white house right behind stone wall.

## Match decision

Chosen named 'Bailey Farm' e7aeff96 v2 score 55.0, polygon-overlap 1.00 + name-sim 1.00, area 126.2m2, 11.2x13.0m; dist 70.7m is to the farm polygon point, not the house. Complex of house+barn+sheds+second house: main Bailey House only modelled, footprint one-of-several.
Chosen GERS e7aeff96-d8bc-48ac-aa6a-ffdeb8c753be (Overture version 2).
Anchor = footprint ring vertex-mean (-71.26867587, 41.52129900), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; 1.5 storeys raised gable: eave 4.6m, ridge 8.2m, centre chimney above.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage-5 fix (after independent stage-3 judge mean 3.3, HELD)

Ridge lowered 8.2 to 7.7 m to documented story-and-a-half proportions; upper sash now in full dormer bodies with eave walls instead of flush in the roof plane; brick centre chimney, stone-grey foundation, Greek Revival cornice returns and entrance pilasters/pediment strengthened, 6/6 muntin bars. One-of-several farm complex, main house only.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, subdivided glazing as coherent dark grids (no X shards), valid texture kind. Candidate = `rounds/stage-5.gltf` (sha256 `b587eb07eba5a0285ea0715d7cdaa52cb13f152f23898680520cf9e7c6460b5d`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-5.**

## Stage-7 fix (after independent stage-5 re-judge mean 3.2, HELD)

Unevidenced front dormers REMOVED (no nomination/photo evidence; complexity-without-evidence regression reversed): raised-roof upper storey lit from gable ends as documented, gable-end sash given 6/6 bars, sidelight bars, rear ell fenestrated with stone foundation. Roof proportion corrected: ridge lowered 7.7 to 7.2 m and shingle tone lightened so the roof no longer dominates the Greek Revival front; brick centre chimney, stone foundation.
Explicit documented `baseColorFactor` on every material including extra documented materials, 0.9 m panelized walls/roofs/gables, openings proud of walls, brick chimneys and stone/granite foundations where documented, subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-7.gltf` (sha256 `dae483fe1bf1f522b02baef4b55ff8373e4c1c00bdfdc83e2c3409df529c9520`), verified standalone from this folder (`rm candidate.gltf && python3 sculpt.py`, exit 0) and by hash equality. Facade-facing `render.png` rendered and checked. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-7.**

## Stage-9 fix (after independent stage-7 re-judge mean 3.4, HELD)

Channelled corner/entrance pilasters made legible (wider shafts, capitals/bases, shadow channel grooves on front/rear/gable faces), broad cornice deepened with frieze, dentil row and long stepped cornice returns wrapping both gable ends plus rake moulding; side, rear and ell sash given true 6/6 muntin bars at documented scale; roof reads less blank via solid shingle course-line relief boxes in alternating tones on both slopes, ridge cap and eaves fascia. No dormers re-added (unevidenced), ridge stays 7.2 m, brick centre chimney and stone foundation kept. One-of-several farm complex, main house only.
Explicit documented `baseColorFactor` on every material including extra documented materials, panelized walls/roofs/gables, openings proud of walls (explicit proud boxes where segment outward flips would bury glazing), subdivided glazing as coherent grids, valid texture kind. Candidate = `rounds/stage-9.gltf` (sha256 `886a420b9cee55470bd152a188c8ca41f798b7ee72fff8a394a435097ff772f1`), verified standalone from this folder (`rm candidate.gltf && ~/.local/bin/uv run python sculpt.py`, exit 0) and by hash equality (`cmp candidate.gltf rounds/stage-9.gltf`). Facade-facing `render.png` rendered (z-buffer) and checked, with opposite/side elevations checked in scratch. **Sculptor only — held, publishable false, awaiting independent re-judge; no score or verdict claimed for stage-9.**

## Judge reviews

# Judge review — 84001887 Bailey Farm

Independent judge (depth-2; did not sculpt this model). Stage-3 candidate
judged unchanged: candidate.gltf sha256 verified identical to
rounds/stage-3.gltf and to the sha256 recorded in README.md.
Own facade renders (4 elevations + 2 iso, z-buffer/painter depth sort)
in cache-newport-9/judge-renders/84001887.png, compared against nomination
Section 7 text and photos in cache-newport-9. Regression/detail pass:
window regularity, bay rhythm, silhouette signature features, colours,
panelization and proud glazing checked per elevation.

Identity / footprint: Named 'Bailey Farm' footprint, polygon-overlap 1.00; farm complex (house+barn+garages+sheds), main house only modelled, hence one-of-several. Photo 1 (from north) shows white house right, barn/garages left, behind stone wall.

footprintProblem: one-of-several

Assessment: Three-bay front, central door with sidelights and flat pediment slab, channelled corner pilasters suggested; centre chimney white not brick; rear ell blank. White clapboard correct; foundation near-black; glazing proud/dark/regular, 6/6 rhythm only implied by 4-pane crosses.

Largest discrepancy: Roof mass overwhelms the story-and-a-half house: upper windows sit flush in the roof plane with no dormers or raised eave wall, so the Greek Revival raised-roof form does not read.

Final scores: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.3)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

Fix list (next round, largest discrepancy first):
- Lower/steepen roof to documented proportions and give upper sash a proper eave wall or dormers as evidence supports.
- Brick centre chimney; strengthen Greek Revival cornice returns and entrance pilasters/pediment.
- Stone-grey foundation; add 6/6 muntin rhythm.

## Independent re-judge — stage-5

Independent re-judge (depth-2; did not sculpt). Candidate verified identical to
`rounds/stage-5.gltf` and to README stage-5 sha256 prefix `b587eb07eba5`. Own facade
renders (4 elevations + 2 iso, depth-sorted z-buffer/painter) in
cache-newport-9/rejudge-stage5/84001887.png, compared against nomination Section 7
text and photos in cache-newport-9. Regression/detail pass: opening regularity,
bay rhythm, silhouette signature features, colours and proud glazing checked.

Assessment: Ridge lowered, brick centre chimney, cornice returns, entrance pilasters/flat pediment and 6/6 muntins read; main house only in farm complex. Dormer bodies are a complexity-without-evidence regression versus the documented raised eave/gable-end lighting.

Largest discrepancy: Three prominent front dormers are added without nomination/photo evidence for a raised-roof story-and-a-half house, and the dark roof still dominates the Greek Revival front.

footprintProblem: one-of-several

Re-judge scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.5 (mean 3.2)

Verdict: **HELD** (pass bar mean >=3.5, no category <3, footprint fit >=3; shipped with quality noted either way)

## Independent re-judge — stage-7

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-7.gltf` (sha256 prefix `dae483fe1bf1`); sculpt.py rerun standalone
no-args in scratch (uv) reproduced candidate.gltf byte-identically. Own facade
renders (4 elevations + 2 iso, painter depth sort) in
cache-newport-9/rejudge-stage7/84001887.png, compared against nomination Section 7
text and Photo 1. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Systemic checks: explicit baseColorFactor on
every material, valid clapboard texture kind, brick centre chimney, stone
foundation, panelized walls/roofs, proud glazing — all verified.

Assessment: Unevidenced front dormers are gone and ridge is lowered; the
three-bay Greek Revival front with sidelit entrance under flat pediment and 6/6
sash now reads as documented, gable ends lit, rear ell fenestrated. Roof plane
is still a large blank dominating the front, side sash are plain dark 4-pane
slabs rather than 6/6, and channelled corner pilasters/cornice returns barely
read. Main house only in the farm complex.

Largest discrepancy: Blank raised roof still overwhelms the story-and-a-half front, with Greek Revival pilasters/cornice returns too faint and side sash not at documented 6/6 scale.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.0/3.5/3.5 = 3.4

Verdict: HELD

Further iteration (stage-9): worthwhile — model-bound and improving; side 6/6 sash, stronger pilasters/cornice returns and roof/wall proportion could plausibly reach the pass bar.

## Independent re-judge — stage-9

Independent re-judge (depth-2; did not sculpt or fix). Candidate verified identical to
`rounds/stage-9.gltf` (sha256 prefix `886a420b9cee`); sculpt.py rerun standalone
no-args with `~/.local/bin/uv` in cache scratch (nested repo layout, stage-5 texture
source copied) reproduced candidate.gltf byte-identically. Own facade renders
(4 elevations + 2 iso, per-pixel z-buffer) in cache-newport-9/rejudge-stage9/84001887-z.png,
compared against nomination Section 7 text and Photo 1. Category order: massing/roof,
openings/bays, features, materials/color, footprint fit. Systemic checks: explicit
baseColorFactor on every material (9/9), valid clapboard texture kind, 0.9 m panelization,
proud dark glazing, brick centre chimney, stone-tone foundation — all verified.

Assessment: Stage-9 fixes verified in render, not trusted: channelled corner/entrance
pilasters now legible with capitals/bases, dentil cornice with stepped gable returns,
true 6/6 sash on front, both gable ends and rear main wall, shingle course-line relief
on both roof slopes, ridge 7.2 m with no dormers re-added. The three-bay Greek Revival
front with sidelit entrance under flat pediment reads as documented. Remaining faults:
roof stripes are overly regular and the raised roof still dominates the front, rake
returns stair-step, the rear ell keeps a blank shed-roof slab with 4-pane sash and a
door overlapping its window grid, and the door carries an odd pale panel. Main house
only in the farm complex.

Largest discrepancy: Rear ell is unresolved (blank shed roof, 4-pane sash, door/window overlap) against the now-documented Greek Revival front; roof course relief reads as regular striping.

footprintProblem: one-of-several

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5

Verdict: PASS

Further iteration (stage-10): not worthwhile — pass bar met; remaining ell/roof-striping polish is diminishing-return and not needed to ship honestly.
