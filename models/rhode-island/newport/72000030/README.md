---
nrhp_ref: '72000030'
name: Newport Steam Factory
state: rhode-island
county: Newport
city: Newport
address: 449 Thames St.
gers_id: 7ba6c339-086d-41cd-859c-2b97fa7e55f6
overture_version: 1
status: finished
lon: -71.3167502
lat: 41.4842472
eave_height_m: 11.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000030
sculpt: sculpt.py
anchor:
  lon: -71.3167502
  lat: 41.4842472
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000009679abae43d451c0aa5c4d43f9bd44407216f6b443d451c0e5d022dbf9bd44404a8caf8740d451c0d9226937fabd4440f7a45d9640d451c0c1502c5cfbbd44400fbcb5a73fd451c0dfc5fb71fbbd44409871aebc3fd451c0de49fa6afdbd44403278f3af40d451c02b155454fdbd44409dcf25c140d451c00d6c3aa7febd4440f5dd08e643d451c0aed9ca4bfebd44409cdabeec43d451c08f4a56eafebd44404d1afe2e47d451c0bf72ce99febd4440dcbddc2747d451c0fb4800edfdbd4440c8748d3b4ad451c0c6353e93fdbd44401c5cdf2c4ad451c09d46ff70fcbd44401bb5673b4bd451c02cd3d457fcbd444009617f234bd451c0506d7022fabd4440224ac5104ad451c056a0713cfabd4440e08849134ad451c09ec20078fabd4440753117024ad451c027ac4324f9bd444059f6c9f646d451c03340587cf9bd444047b9eaf046d451c045c5eef1f8bd44409679abae43d451c0aa5c4d43f9bd4440
  bbox:
  - -71.3170918
  - 41.4841597
  - -71.3163852
  - 41.4843419
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 950b0bd7-32e3-490a-a831-62f2e515bbac
  rejudge_agent: 5fcb081e-f351-4db3-9cac-6c821e17e44b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000030 — Newport Steam Factory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `9ac5ef86a4cd6d1cd3a15dcf362bf87e4347e2201ab779757c960635714fd560`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'rectangular masonry building, about 48 feet by 120 feet, eleven bays long, three-and-a-half stories high with a gable roof. Masonry walls, made of green granite from Jamestown, roughcut and laid in random patterns'; windows evenly north/south long sides, double-hung twelve-light, ground floor taller; 'square entrance and stair tower projects from the center of the north side... now terminates with a low pitched roof about the height of the main roof ridge, originally square wooden belfry arched louvered' (belfry gone, low roof modelled); 'Later brick buildings adjoin the original stone one at both ends, higher on the east and lower on the west'. Photo 1 shows later brick east building foreground, stone mill behind. Main stone block modelled at documented 120x48ft centre of merged footprint, brick ends filling remainder.

## Match decision

REASSIGNED from pool, provisional: top fragment a0f870e0 (score 34.1, 5.9m, area 59.5m2) REJECTED as fragment-scale for 120x48ft factory; chosen 7ba6c339 v1 area 871m2, 59x20m waterfront merged group (stone factory + later brick ends per nomination), west of NRHP point, published coords 41.48417,-71.31611 at its east edge. Documented stone block inset centre, footprint too-big/one-of-several.
Chosen GERS 7ba6c339-086d-41cd-859c-2b97fa7e55f6 (Overture version 1).
Anchor = footprint ring vertex-mean (-71.31675019, 41.48424719), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three-and-a-half storeys eave 11.6m, gable ridge 14.8m, north stair tower to ridge height; brick ends higher east/lower west.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

documented 120x48 ft, 11-bay stone block dominates; brick ends narrowed/lowered/articulated with plain sash (invented arched windows removed); tall chimney removed and heights reconciled (total = ridge 14.8 m); granite toned to rough grey-green. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'stone', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, bbox/materials verified (facade render timed out in this run; re-render before judging). Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

granite darkened to rough grey-green (wall 0.52,0.55,0.50 to 0.46,0.49,0.43, stone texture) with flat granite lintels/sills, floor-line string courses and bay piers, so window heads read flat (not arched) and random-granite articulation shows. Brick ends articulated: string courses, flat lintels, corner quoins and an east entrance on the east block; lintels, end windows, gable oculus and bands on the west block; brick tone muted. Documented 120x48 ft stone block still dominates; height 14.80 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'stone'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 672397a2b3a7ca0427f4e462243b992c795b8669cf4dfa6444bc6da283432c80; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

granite rough and random: irregular proud ashlar blocks of varying size, offset and tone (wall/trim) laid in the pier zones and spandrels of both long facades over a darker green-grey granite wall (0.42,0.47,0.40), clear of the sash, so the Jamestown granite reads rough-random rather than smooth/uniform. Brick ends muted: brick desaturated to brown-grey (0.52,0.41,0.34), east end pulled in/lowered (25.6 m, eave 11.4 m), west end pulled in/lowered (gabled to 9.9 m), windows/quoins/bands/oculus refitted -- no longer saturated-red blocks. Documented 120x48 ft stone block still dominates. Bbox 51.4x19.0 m, height 14.80 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'stone'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 658927057b1f337fabcd0feac1c93dd8ed22063ef5f1a8b0cf7b966c963ea3c1; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000030 Newport Steam Factory

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000030-facade.png, 72000030-opp.png), not sculptor render.png.

Final scores: massing 3.0, openings 3.5, features 3.0, materials 3.0, footprint 2.5, mean 3.00
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Merged group overwhelms the documented 120x48 ft, 11-bay stone block: brick ends are large blank/arced blocks and total height 16.2 m vs README 14.8 m, so stone mill does not read as the principal building.
footprintProblem: too-big

## Identity / footprint
REASSIGNMENT PROVISIONAL. Rejecting fragment-scale top candidate for a 120x48 ft factory is justified; chosen 7ba6c339 is a merged waterfront group (871 m2, 59x20 m) = stone factory + later brick ends per nomination, published coords at east edge. Documented stone block inset centre; too-big/one-of-several, anchor unverified.

## Assessment
- Massing: 3.5-storey gabled stone block + north centre stair tower + higher-east/lower-west brick ends present in principle; east brick end blank side dominates facade view.
- Openings: evenly spaced north/south sash, taller ground floor, 12-light grids suggested; bay count around tower ~10 readable vs 11 documented; brick-end arched windows invented.
- Features: stair tower to ridge with low roof suggested; lost belfry correctly absent; mill sash mullions coarse.
- Materials: green-grey granite tint overdone/smooth (text: green Jamestown granite, rough random), brick ends plausible; explicit colours, no blank material; 66 degenerate tris.
- Footprint: merged too-big inset, fp 2.5.

## Fix list
1. Subordinate/articulate brick ends with documented openings, restore 11 clear bays + taller ground floor on stone block.
2. Tone granite to rough grey-green stone; reconcile heights (16.2 vs 14.8 m); remove degenerate tris.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.0, materials 3.0, footprint 3.0, mean 3.20
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Stone block now dominates but granite is smooth mint-grey with arched-looking window heads, and brick ends remain large plain red blocks at the east azimuth; rough random Jamestown granite texture absent.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 380669f108be...), different from stage-3; bbox 52.5x19.0 m, height 14.8 m = README ridge (16.2 m error and tall chimney removed); 0 degenerate tris (was 66).
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000030-sheet.png rendered by re-judge (fixer render had timed out; sculptor render.png not used) vs README Section 7/photo evidence.
- Documented 120x48 ft, 11-bay, 3.5-storey stone block reads as principal building centre; taller ground floor, north centre stair tower to ridge with low roof, lost belfry correctly absent; brick ends narrowed/lowered, plain sash, invented arched windows removed.
- Granite toned grey-green but over-smooth/pale; mill sash mullions coarse. Merged too-big footprint with documented block inset, FP 3.0.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Granite is now darker grey-green with articulation but still smooth/uniform with no rough random Jamestown texture, and the articulated brick ends remain prominent saturated-red blocks, especially the east end.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 672397a2b3a7..., different from stage-5; bbox 52.5x19.0 m, height 14.8 m = README ridge; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000030-stage7-sheet.png vs README Section 7/photo evidence.
- Granite/brick-ends check PASS: documented 120x48 ft 11-bay 3.5-storey stone block dominates centre, flat lintels/sills + string courses + bay piers make window heads read flat (not arched), taller ground floor, north centre stair tower to ridge with low roof, lost belfry correctly absent; brick ends articulated (string courses, flat lintels, quoins, east entrance, west oculus/bands), east higher/west lower.
- Merged too-big footprint with documented block inset, footprint 3.0; smooth materials keep mean just below bar.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 4.0, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Irregular granite blocks now risk a patchy/camouflage read and mill sash mullions remain coarse; merged industrial footprint is too big with the documented stone block inset.
footprintProblem: too-big

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 658927057b1f...; bbox 51.4x19.0 m, height 14.80 m; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000030-stage9-own-sheet.png vs README Section 7/photo evidence.
- Granite/brick-ends check PASS: darker green-grey wall with irregular proud ashlar of varying size/offset/tone in pier zones/spandrels reads rough-random Jamestown granite clear of sash, flat lintels/string courses keep heads flat, documented 120x48 ft 11-bay 3.5-storey block dominates with taller ground floor and north stair tower/low roof (lost belfry absent), brick ends muted brown-grey, pulled in/lowered (east higher, west lower with oculus/bands) and no longer saturated-red blocks.
