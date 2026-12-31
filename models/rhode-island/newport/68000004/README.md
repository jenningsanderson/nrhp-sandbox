---
nrhp_ref: '68000004'
name: Trinity Church
state: rhode-island
county: Newport
city: Newport
address: Spring and Church Sts.
gers_id: 471265d4-0027-46f3-8b46-a9d097eb5453
overture_version: 3
status: finished
lon: -71.3132513
lat: 41.4872977
eave_height_m: 8.2
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/68000004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/68000004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/68000004
sculpt: sculpt.py
anchor:
  lon: -71.3132513
  lat: 41.4872977
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000085b1852007d451c075caa31b61be44402fc95c740dd451c0334ba71a62be44404c3e2c8a0dd451c05727c2e160be4440cf47beb70ed451c07bcf921161be4440db96b7d90ed451c0db81df2b5fbe4440b2906fa50dd451c0b8d90efc5ebe444046674fb80dd451c0c4a16deb5dbe44400eac996b07d451c030a017ee5cbe444085b1852007d451c075caa31b61be4440
  bbox:
  - -71.3134064
  - 41.487211
  - -71.312935
  - 41.4873689
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 0511d4dc-6a03-47ab-ad1b-38e8f9d36cf9
  rejudge_agent: c231b3f6-3748-4bb8-9044-2e8ac061c311
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 68000004 — Trinity Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'two story rectangular frame and clapboard building with gable ends and a low pitched roof'; 'Two rows of round-headed windows run along the north and south sides'; steeple 'tall square wooden tower', lantern with round-headed windows, spire, 'Tall slender cones' at corners. Photos: white clapboard, black shutters, clock on tower, pedimented side door, multi-stage spire with pinnacles.

## Match decision

confident score 144.9 point-in-footprint name-exact 'Trinity Church', area 491.0 m2; footprint elongated (39 m) so nave+tower inset at documented scale, flag too-big.
Chosen GERS 471265d4-0027-46f3-8b46-a9d097eb5453 (Overture version 3, release 2026-12-16.0),
score 144.9, dist 0.0 m, area 491.0 m2,
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00 of footprint', "name-sim 1.00 'Trinity Church'"], Overture name 'Trinity Church'.
Anchor = footprint ring vertex-mean (-71.31325131, 41.48729770), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 8.2 m, total 29.5 m — 2-story nave + tall tower/spire from photos; Overture h5.2 is not church height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Stage-5 fix (judge 2.90 HELD, too-big)
Nave rebuilt at documented HABS size 96x46 ft (29.3x14.0 m, 7 bays) excluding
the tower, inset in the 38.5 m elongated footprint (tower west u -11.5..-6,
nave u -6..23.3) instead of filling it; tower moved to the documented west
end. Two separate round-headed window rows with wall/beltcourse between and
shutters split per row (no merged tall slabs); white spire + lantern cap,
open arched belfry lights on all four faces, clock discs, corner pinnacles,
pedimented south door with round window. Candidate = `rounds/stage-5.gltf`,
md5 4575d2a77395b7787b8e845012bff3c8, standalone exit 0, renders verified.
Footprint problem remains too-big (flag kept); awaiting re-judge, held.

## Judge reviews

# JUDGE — 68000004 Trinity Church (Newport tranche N3, independent judge)

Final scores: 3.5/2.5/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Two documented rows of round-headed nave windows merge into single tall black slabs, and the 34 m nave fills the elongated too-big footprint instead of a documented-scale inset.
footprintProblem: too-big

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/68000004-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident (name-exact, point-in-footprint) but footprint elongated 39 m / 491 m2, flagged too-big. Candidate hash = rounds/stage-3.gltf (md5 a321557a...).
Massing/roof 3.5: rectangular nave, low-pitched gable roof, west tower with lantern and spire to 29.5 m — silhouette recognisable from all azimuths.
Openings/bays 2.5: nomination/photos show two distinct rows of round-headed windows with shutters on north/south; model renders each bay as one merged tall black slab with a white notch. East arched window present; side pedimented door with round window only crudely suggested.
Features 3: clock disc, corner cones/pinnacles and lantern windows present; arcaded belfry stage is solid (no arched openings), urns absent.
Materials 3: white clapboard correct, but spire is dark grey/black where photos show a white spire; roof dark is correct.
Footprint fit 2.5: model bbox ~34x17 m — the claimed documented-scale inset barely insets; nave is over-long relative to tower/height and to the real church, so the too-big footprint drives the form.
Stage-5 fix list: (1) split nave bays into two separate round-headed rows with wall between and shutter hints; (2) shorten nave to documented scale centred on the footprint, tower at west end; (3) white spire, open belfry arches; (4) pedimented north door with round window.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Steeple stages are compressed: lantern/belfry box is wide and spire short/thick versus photo's slender multi-stage steeple with urns; black shutters merge with sash.
footprintProblem: too-big

Candidate = rounds/stage-5.gltf (stage-5), md5 4575d2a77395b7787b8e845012bff3c8, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/68000004-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity confident name-exact/point-in-footprint; footprint 497 m2, ~39x17 m elongated, too-big flag correctly kept.
Massing/roof 3.5: documented nave 29.3x14.0 m (96x46 ft) inset in footprint (tower west u-11.5..-6, nave u-6..23.3 vs footprint u-12.7..25.8), low-pitched gable roof, west tower to 29.5 m; spire proportions compressed.
Openings/bays 3.5: two separate round-headed rows (7 bays, wall/beltcourse between, shutters split per row — no merged slabs), east great window, tower openings; sash/shutter contrast lost (all black).
Features 3.5: white spire and lantern cap, open arched belfry lights, clock discs, corner pinnacles/cones, pedimented south door with round window; urns absent.
Materials 4: white clapboard/trim/spire, dark roof/glazing as photos.
Footprint fit 3: documented-scale inset no longer fills too-big footprint; exact placement within elongated footprint remains footprint-driven.
