---
nrhp_ref: '70000024'
name: King, Edward, House
state: rhode-island
county: Newport
city: Newport
address: Aquidneck Park, Spring St.
gers_id: 94137c66-ac18-427f-aeb9-a7c609ef278c
overture_version: 3
status: finished
lon: -71.3108284
lat: 41.4820739
eave_height_m: 10.5
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000024.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000024.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000024
sculpt: sculpt.py
anchor:
  lon: -71.3108284
  lat: 41.4820739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000d80ddb16e5d351c0c068458ab7bd44400da59b69e7d351c00d349f73b7bd4440484a1f5fe7d351c0867071f9b4bd444084c19030e7d351c0afef1efbb4bd44400744882be7d351c04b4453d1b3bd4440cbcc165ae7d351c021c5a5cfb3bd4440d1d10550e7d351c034f44f70b1bd4440a23c98b9e5d351c0ab6c697fb1bd4440e4fd13b7e5d351c0db38bde6b0bd44401ad2f24de4d351c0283229f4b0bd4440d9107750e4d351c0f965d58cb1bd4440ebf4cd47e3d351c0f360e696b1bd444015747b49e3d351c00a2debfeb1bd4440927e56f4e2d351c05d2b4602b2bd4440cd3ae3fbe2d351c0158db5bfb3bd4440bc00a02fe2d351c0514942c7b3bd4440da5e6633e2d351c05c959fafb4bd4440a490bf0fe2d351c086144db1b4bd44408649021ee2d351c03166a60fb8bd4440a3a190aee3d351c0baed8c00b8bd44407a22e3ace3d351c07ea7c98cb7bd4440bb6d9516e4d351c096e99788b7bd4440024b091ce4d351c007fb65e6b8bd4440ea4aba1ce5d351c0a1bf2bddb8bd4440d80ddb16e5d351c0c068458ab7bd4440
  bbox:
  - -71.3109993
  - 41.4819611
  - -71.3106727
  - 41.4822052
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
  sculptor_agent: 783ccb3d-2719-4799-9c8f-a91d703a1657
  judge_agent: 6d30f998-e2da-467f-b2d9-0ae56d16aea7
  fix_agent: 0511d4dc-6a03-47ab-ad1b-38e8f9d36cf9
  rejudge_agent: c231b3f6-3748-4bb8-9044-2e8ac061c311
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000024 — King, Edward, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone exit 0 and hash-equal 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'basically square in plan', brick 'originally painted beige' with sandstone cornices/brackets/string-courses/window dressings, wood porches/balconies/hoods; parts 'two or two-and-a-half storeys, in others three storeys', hip and gable roofs, 'rectangular tower rising in the south-west portion', service wing east, round-headed dormers. Photos/plan: Italian Villa, tall tower block with triple arched attic windows, balcony with hood, arcaded/porch elements, bracketed cornices.

## Match decision

confident score 90.0 point-in-footprint area 546.1 m2 square-plan mansion; footprint includes service wing/veranda extents.
Chosen GERS 94137c66-ac18-427f-aeb9-a7c609ef278c (Overture version 3, release 2026-12-16.0),
score 90.0, dist 0.0 m, area 546.1 m2,
evidence ['point-in-footprint', 'dist 0.0m'], Overture name None.
Anchor = footprint ring vertex-mean (-71.31082839, 41.48207388), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented baseColorFactor on every
   material, panelized walls/roofs, opening planes proud of walls.
Heights: eave 10.5 m, total 14.8 m — 2 to 3 storeys, taller SW tower part; Overture h7.3 low.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks. Held, publishable false, awaiting independent judge.

## Stage-5 fix (judge 3.30 HELD, one-of-several)
Blank az90/service elevation, gable wing and west elevations fenestrated with
arched bays (service wing north/south, west part, main west/east strips,
tower west/north) per photo/plan; hip/gable roofs steepened so caps no
longer read as flat slabs; bracketed cornices all round; arched south
entrance with hood; extra round-headed dormers. Candidate =
`rounds/stage-5.gltf`, md5 347538688cc20f42477da37bbd4d6278, standalone
exit 0, renders verified (no blank elevation). Awaiting re-judge, held.

## Judge reviews

# JUDGE — 70000024 King, Edward, House (Newport tranche N3, independent judge)

Final scores: 3.5/2.5/3.5/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Entire az90 elevation is a blank wall with no openings; roof/tower caps are flat dark slabs.
footprintProblem: one-of-several

Scores are Massing/Openings/Features/Materials/Footprint-fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3.
Method: candidate hash verified = rounds/stage-3.gltf; README match/evidence and nomination Section 7 + photos in cache-newport-3 read; own z-buffer renders at az 0/90/180/270 + iso 35/215 (cache-newport-3/judge-renders/70000024-z.jpg) compared with nomination photos. Judge did not sculpt this model.

Identity confident: point-in-footprint, 546.1 m2 square-plan mansion incl. east service wing/veranda extents (one-of-several). Candidate hash = rounds/stage-3.gltf (md5 d8661a8c...).
Massing/roof 3.5: cubic Italian Villa mass, taller SW tower part, varied 2-3 storey heights, gable wing and porch; hip/gable roof contrast weak — caps read as flat slabs.
Openings/bays 2.5: front triple arched attic windows, tall arched bays and balcony match photo; az90 elevation completely blank, gable wing blank, side elevations only 3 regular arched bays.
Features 3.5: tower, balcony with hood slab, porch on posts, round-headed dormer, string courses; bracketed cornices and sandstone dressings only bands.
Materials 3.5: beige-painted brick with pale sandstone trim explicit, close to nomination.
Footprint fit 3.5: model fills footprint incl. service wing; veranda extents simplified as flagged.
Stage-5 fix list: (1) window the blank az90/service elevation and gable wing from photos; (2) pitched hip/gable roof planes with bracketed cornice; (3) arched entrance treatment on front.

## Independent re-judge — stage-5 (stage-3 rematch for Touro)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Arched entrance and former veranda/porch composition are not legible, round-headed dormers are token-sized, and some upper west wall remains blank.
footprintProblem: one-of-several

Candidate = rounds/stage-5.gltf (stage-5), md5 347538688cc20f42477da37bbd4d6278, hash-equal verified.
Method: candidate md5 verified hash-equal to claimed round; README evidence/match read; nomination Section 7 text + photos in cache-newport-3 read/viewed; own C z-buffer facade renders az0/90/180/270 + iso35/215 (cache-newport-3/rejudge-renders/70000024-rejudge.jpg) compared with photos/text. Judge did not sculpt these models. Scores Massing/Openings/Features/Materials/Footprint-fit; PASS bar mean>=3.5, none<3, footprint>=3.
Identity confident point-in-footprint, footprint ~553 m2 square-plan mansion incl. east service wing/veranda extents (one-of-several).
Massing/roof 3.5: cubic Italian Villa mass, taller SW tower portion, varied 2-3 storey heights, east service/gable wing and west lower part; hip/gable roofs now pitched with contrast, no flat-slab caps.
Openings/bays 3.5: no blank elevation — service wing, gable wing, west/east and tower faces fenestrated with regular arched bays; front triple arched attic windows and tall arched bays match photo.
Features 3.5: tower, balcony with hood/rail, porch/porte slab on posts, bracketed cornices/string courses, extra round-headed dormers; sandstone dressings only bands.
Materials 3.5: beige-painted brick, pale sandstone trim, dark roofs as nomination.
Footprint fit 3.5: model fills footprint incl. service wing; veranda extents simplified as flagged.
