---
nrhp_ref: '72000029'
name: Newport Artillery Company Armory
state: rhode-island
county: Newport
city: Newport
address: 23 Clarke St.
gers_id: 4d2dd75a-0379-499e-ad8e-0a1ce3499fd0
overture_version: 3
status: finished
lon: -71.313798
lat: 41.4890991
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000029.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000029.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000029
sculpt: sculpt.py
anchor:
  lon: -71.313798
  lat: 41.4890991
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000009cac8b411d451c0c2ca57b89bbe44404770c8ab18d451c0fd9a51989cbe44409a9c35d318d451c0707610e099be44405cf635dc11d451c035a6160099be444009cac8b411d451c0c2ca57b89bbe4440
  bbox:
  - -71.3140152
  - 41.4890442
  - -71.3135807
  - 41.4891539
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 06df5bf4-9afb-42ea-ad4a-9d193d1dc610
  rejudge_agent: 3a2a9a5c-f4ba-4897-9344-489155605be0
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000029 — Newport Artillery Company Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `091b5c0e2d9c4553d1c214d6204e3fb916243b69d12d160258e4f8890d733502`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 1835 Alexander MacGregor, random ashlar native stone, 'modest gable... simple, but relatively heavy, temple form. He rusticated the corners and the main doorway. A long lintel over the double, panelled doors reads 1741 Artillery Company'; 'narrow lot... with 28 feet of frontage; structure originally no more than 50 feet deep. In 1873 addition to rear, increasing east-west bays from four to eight'; between Second Congregational Church right and Robert Stevens house left; 1906 gable raised for second story, 'five windows across the upper facade', granite belt course along sides, iron bars front windows, iron shutters side windows; 'large, relief-carved wooden eagle applied to the gable or tympanum in 1860... set against a red-painted wooden semicircular background. Two triangular panels with embedded cannonballs flank the eagle'. Photo 1 east gable front confirms eagle, 5 barred windows, double doors, rusticated quoins. Eagle modelled as light relief disc/wing blocks on dark semicircle (red noted, palette-limited).

## Match decision

REASSIGNED from pool, provisional: top point-in candidate d1907ab0 (score 90.0, area 530m2, named JPT Film & Events Center) REJECTED - that is the adjacent Clarke Street Meeting House (71000020, 15 Clarke St, same candidate/point); chosen 4d2dd75a v3 named 'Artillery Company of Newport Military Museum', area 329m2, 36x12m, ~54m south, long east-west hall form matching 8 east-west bays. Model inset to documented 28ft (8.5m) frontage within wider footprint.
Chosen GERS 4d2dd75a-0379-499e-ad8e-0a1ce3499fd0 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.31379795, 41.48909905), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Raised second storey eave 7.6m, gable ridge 10.6m; Overture h8.69 for named footprint consistent.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

eagle relief (spread wings, body, head, tail fan) on RED semicircular ground (accent = signature red) flanked by triangular cannonball panels; frontage inset to documented 28 ft (8.53 m); quoins toned, iron bars/shutters added, lintel lettering not modelled. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'stone', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

eagle rebuilt from convex relief pieces -- raised spread wings with feather grooves, tapered body with small shield breast, proud disc head + beak, grooved tail fan -- on an enlarged red semicircular ground (4.4 m wide), so it reads as a legible eagle, not star shards; triangular cannonball panels enlarged with cannonballs proud of the panel (previously hidden behind it). Width documented: frontage across the gable is 8.54 m = the documented 28 ft exactly; the axis-aligned bbox (31.4x11.8 m) is inflated by the 30 m depth rotated -5 degrees and is not the frontage. Height 10.60 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'stone'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 f90d98d15899e0ecf69b02ebbfc44bbe472aadf46fd8607e820dc8cbc5e93d88; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

eagle legible at facade scale: enlarged on a 5.2 m red semicircular ground over a stone tympanum (was dark roof) with reduced roof overhang so nothing obscures it; eagle built from solid relief pieces -- stepped spread-wing feather bars with red grooves, body, shield breast with stripes, proud disc head and beak, tail fan with grooves -- after thin polyface wings were seen to shard in the facade render and were replaced. Cannonball panels enlarged with pale borders, red fields and bigger proud cannonballs. Frontage remains the documented 28 ft (8.54 m). Bbox 32.5x11.8 m (rotation-inflated), height 10.60 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'stone'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 c34688e219156fa3481eea2bca597cfbcfd4f81173a2edbd31211e9521a77c3f; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 10 (re-judge fix, final round)

eagle rebuilt as a relief-carved silhouette at facade scale, replacing the abstract stepped bars/disc head: raised spread wings of four overlapping tapered primary-feather blades with red feather grooves over a covert wing mass, tapered body with red shield breast (pale chief and stripes), head turned to viewer's right with hooked red beak and dark eye, neck ruff, legs with three-toed talons either side of a wide grooved tail fan. Every piece is a convex extruded relief prism (front face + side walls) sitting proud of the 5.2 m red semicircular ground (relief fronts u=16.86-17.16, clear of the panelization-scaled semicircle at u=16.59), with a dark shadow silhouette behind the pale carving so it reads against the red. Triangular cannonball panels kept unchanged (pale borders, red fields, proud cannonballs). Frontage remains the documented 28 ft (8.54 m). Bbox 31.9x11.8 m (rotation-inflated), height 10.60 m, 4,668 triangles, 0 degenerate. Systemic: explicit baseColorFactor on every material (wall/roof/trim/accent), panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'stone'. Standalone `python sculpt.py` verified (no arguments, reproducible hash on rerun); `candidate.gltf` = `rounds/stage-10.gltf`, sha256 d68edacf44603032f8f6ba87a22fb344726eb9808d26f2ffbfc2074ff5989b6e; facade render (`render.png`), eagle crop and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000029 Newport Artillery Company Armory

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000029-facade.png, 72000029-opp.png), not sculptor render.png.

Final scores: massing 3.5, openings 3.5, features 2.5, materials 3.0, footprint 2.5, mean 3.00
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Eagle tympanum is a black disc with a beige T-bar — not the relief-carved wooden eagle on a red semicircular background flanked by triangular cannonball panels; signature feature invented/wrong.
footprintProblem: too-big

## Identity / footprint
REASSIGNMENT ACCEPTED, provisional. Rejecting top point-in d1907ab0 (named JPT Film & Events Center = adjacent Clarke Street Meeting House, 71000020, 15 Clarke St) is justified; chosen 4d2dd75a named 'Artillery Company of Newport Military Museum' ~54 m south with long E-W hall form matches 23 Clarke St / 8 E-W bays. Footprint 36x12 m too-big vs documented 28 ft frontage, inset claimed but bbox still 33.3x12.1 m.

## Assessment
- Massing: long temple-form hall, raised 2nd storey, gable ridge 10.77 m — good; frontage wider than 28 ft documented.
- Openings: 5 upper front windows (grouped 1+3+1), double panelled doors, side bays ~7-8 with belt course; iron bars/shutters not readable.
- Features: rusticated quoins exaggerated as stacked blocks; lintel lettering plain plaque; eagle/cannonball panels wrong (above).
- Materials: native random-ashlar stone palette plausible, too smooth/uniform; red eagle background missing (palette limit not acceptable for signature); explicit colours, 0 degenerate tris.
- Footprint: named reassignment sound, too-big inset, fp 2.5.

## Fix list
1. Model eagle relief (body/wings/head) on RED semicircle with triangular cannonball panels.
2. Inset to 28 ft frontage or document wider present frontage; tone quoins to rusticated corners; add bars/shutters.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.30
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Eagle is now on a red ground but reads as red/white star shards in the tympanum, not a relief-carved eagle with triangular cannonball panels; bbox width 11.8 m still exceeds documented 28 ft (8.5 m) frontage.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 0cf4c54a88c1...), different from stage-3; bbox 31.3x11.8 m, height 10.6 m = README; 0 degenerate tris.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000029-sheet.png vs README Section 7/photo evidence.
- Red semicircular ground (accent 0.62,0.16,0.12) and light wing/body relief present, quoins toned, 5 upper front windows, double doors, 8 side bays, belt course, bars/shutters suggested; lintel lettering correctly not modelled.
- Temple-form long hall and raised second storey good; stone palette plausible but smooth. Named reassignment sound, too-big footprint, FP 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.0, materials 3.5, footprint 3.0, mean 3.30
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Eagle still does not read as a relief-carved eagle at facade scale: white grooved wing blocks and a triangular body on a partly obscured red ground, with triangular cannonball panels as small red shards at the tympanum corners.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 f90d98d15899..., different from stage-5; bbox 31.4x11.8 m, height 10.6 m = README; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000029-stage7-sheet.png and facade crop 72000029-stage7-facade.png (az90) vs README Section 7/photo evidence.
- Frontage check PASS: gable frontage 8.54 m = documented 28 ft; axis-aligned bbox width is rotation-inflated depth, not frontage (README explanation accepted). Temple-form long hall, 5 upper front windows, double doors, rusticated quoins, belt course, 8 side bays all read; lintel lettering correctly not modelled.
- Stone palette plausible but smooth. Named reassignment sound, too-big footprint, footprint 3.0; signature eagle keeps features at 3.0.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Eagle is larger and unobscured but still reads as abstract stepped white bars/body/disc head on the red semicircle rather than a relief-carved eagle at facade scale, despite legible cannonball panels.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 c34688e21915...; bbox 32.5x11.8 m (rotation-inflated, frontage documented 28 ft), height 10.60 m; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000029-stage9-own-sheet.png vs README Section 7/photo evidence.
- Eagle/cannonballs check PARTIAL: 5.2 m red semicircular ground over stone tympanum is unobscured, shield breast/stripes, head/beak and tail fan present, triangular panels with pale borders/red fields/proud cannonballs now legible; but wing feather bars are too horizontal/blocky to read as spread eagle wings. Five upper windows, double doors, rusticated quoins, belt course and long stone sides otherwise match evidence.

## Independent re-judge — stage-10

Independent re-judge (depth-2), did not sculpt or fix. Candidate = stage-10, final round.
Re-judge scores: 3.5/3.5/4.0/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Eagle emblem is oversized against the nomination photo — 5.2 m red semicircle / ~5.0 m wingspan (61% of the 8.54 m facade vs ~46% in the photo) with 1.95 m cannonball triangles filling the tympanum corners where the photo shows small panels at the emblem base, and the photo's draped-flag swags below the eagle are replaced by a grooved tail fan; wings read flat/horizontal rather than raised.
footprintProblem: too-big

- Score order as in prior blocks: massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0. Pass bar met exactly: mean 3.50, no category <3, footprint 3.0.
- Candidate verified byte-identical to rounds/stage-10.gltf (sha256 d68edacf44603032f8f6ba87a22fb344726eb9808d26f2ffbfc2074ff5989b6e); bbox 31.9x11.8 m (rotation-inflated), height 10.60 m, 4,668 tris, 0 degenerate. Standalone `uv run python sculpt.py` (no args) exit 0 and reproduced candidate.gltf with identical sha256.
- Own z-buffer renders in cache-newport-5/judge10/ (own-sheet.png facade/oblique/side/rear, own-facade-big.png, own-eagle-crop.png) judged against nomination Section 7 text and Photo 1 (east gable front) extracted from cached 72000029-Photos.pdf; sculptor render.png not relied on.
- Eagle check PASS with scale caveat above: at facade scale it now reads unambiguously as a relief eagle — spread wings with primary-feather blades and red grooves, tapered body, red shield breast, head turned viewer's-right with hooked red beak and eye, talons flanking grooved tail fan — proud of the red semicircle, flanked by legible triangular cannonball panels. This resolves the stage-9 largest discrepancy (abstract stepped bars/disc head), hence features 3.5 -> 4.0; no other category changed.
- Massing/openings: long temple-form stone hall, 28 ft (8.54 m) gable frontage, raised second storey, five upper front windows (centre three merge into one glazed grid, unlike the photo's stone piers), double doors under blank lintel (lettering not modelled), rusticated quoins present but sparse/tab-like at corners, belt course wraps the front where the photo shows none (text: sides only), 8 side bays x2 storeys with lower shutters, dark coherent glazing proud of walls, sash at plausible scale.
- Materials/systemic: explicit baseColorFactor on all 4 materials (wall/roof/trim/accent), valid plain_texture kind 'stone' only, panelized walls/roofs (0.9 m), openings proud, no chimney, no near-black foundation (stone walls to grade), dark roof/tympanum consistent with photo's shingled gable; stone palette plausible but smooth/uniform in flat render.
- Footprint: named reassignment to 'Artillery Company of Newport Military Museum' footprint remains sound and model is inset to documented 28 ft frontage / ~30 m depth (8 bays), but the Overture footprint itself (36x12 m) is wider than the documented building, so footprintProblem stays too-big at 3.0. Ship honest score; no further rounds.
