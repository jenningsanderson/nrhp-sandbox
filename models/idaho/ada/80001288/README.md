---
nrhp_ref: '80001288'
name: Eagle Adventist Schoolhouse
state: idaho
county: ada
city: Eagle
address: NW of Eagle
gers_id: dac86967-bfbd-4956-97fb-a6e3f0e12c41
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.37200864285714
lat: 43.70544464285714
eave_height_m: 4.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001288
sculpt: sculpt.py
anchor:
  lon: -116.37200864285714
  lat: 43.70544464285714
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000a774b0fecf175dc0b2101d0247da454085d21742ce175dc0ac1f9be447da4540e4c0abe5ce175dc03944dc9c4ada45400e881057ce175dc08c9e5be84ada454090662c9ace175dc0381092054cda4540c0046eddcd175dc02c62d8614cda454008e57d1ccd175dc069fcc22b49da454032c687d9cb175dc0e02c25cb49da454008cbd8d0cd175dc059164cfc51da4540247cef6fd0175dc0cbbdc0ac50da4540d1217024d0175dc00de198654fda45406b28b517d1175dc0a81b28f04eda45408484285fd0175dc027a5a0db4bda4540836a8313d1175dc033535a7f4bda4540a774b0fecf175dc0b2101d0247da4540
  bbox:
  - -116.372137
  - 43.705292
  - -116.371817
  - 43.705627
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80001288 — Eagle Adventist Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details), `stage-5.gltf` (stage-5 fix, = candidate byte-identical).
Status held: awaiting independent re-judge of stage-5. Judge scores in JUDGE.md are the pre-fix stage-3 scores, untouched.

## Stage-5 fix (2026-12-31, one round, stop for re-judge)

Roof pitches steepened to the photo (ridges 8.55 m); belfry rebuilt taller and narrower with arched openings on all four faces, eave cornice and steep hip cap to the 9.8 m total; windows enlarged; south and porch walls fenestrated; shed dormers enlarged; plinth tightened to a 0.15 m slab around the ell schoolhouse instead of the full merged-complex outline (later additions not modelled as a dark slab — too-big cap stands).
Status remains HELD pending independent re-judge; JUDGE.md scores untouched. Candidate = `rounds/stage-5.gltf` (byte-identical). FOOTPRINTS/anchor unchanged; wall baseColorFactor white/absent with texture carrying colour, trim cream [0.88,0.83,0.72], accent [0.10,0.14,0.18].

## Evidence (Section 7 read; Photos PDF viewed)

Frame clapboard former Adventist school facing east; ell-shaped main body, side-facing gables on long lateral wing, forward gable on short southeast ell, shed-roofed intersection with main entrance, hip-roofed enclosed belfry, north enclosed porch, shed dormers, half-hexagonal east bay. Photo from northeast.

## Match decision

Candidate 0 dist 29.3 m, area 528 m2 complex outline SW of Ballantyne/Floating Feather; ell school inset on demoted plinth remainder (later additions). Rejected candidate 1 (643 m2, 39.6 m, larger complex north).
Anchor = footprint ring vertex-mean (-116.37200864285714, 43.70544464285714), never the NRHP point
(-116.37170358899999, 43.70583009600006). County verified Ada in matches record.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -70.7 deg from east);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.6 m / total 9.8 m from documented dimensions,
documented wall heights where given, and photo proportion. Wall [0.88, 0.85, 0.78, 1], roof [0.36, 0.33, 0.3, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: Merged outline does not isolate school; inset ell dimensions from photo/text; retaining wall not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 80001288 Eagle Adventist Schoolhouse (stage-3)
Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: 528 m2 merged complex outline overstates the ell schoolhouse — too-big; belfry squat, roof pitch low
footprintProblem: too-big

Ell-shaped clapboard school with side gables on the long wing, forward gable on the short ell, shed-roofed entrance intersection, enclosed hip-roofed belfry, north porch and half-hexagonal bay, broadly as documented/photo; white clapboard texture correct. Roof pitch is lower than the steep photo roofs, belfry is squat, windows small, and the inset school sits on a dark plinth slab extending well beyond it in plan/iso (later additions). Inset-never-fill is correct in principle but the outline is too-big, capping the verdict. Height 9.8 m, 4,340 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (front/back/ends/plan/iso; diagonal projections combine adjacent facades where the footprint frame is rotated) checked against cached NPS Text (Section 7) and Photos, README claims and idaho-matches.json. Wall baseColorFactor is white/absent with texture carrying colour in all candidates; cream trim [0.88,0.83,0.72] noted where it forms blank secondary volumes. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no footprint cap.

## Re-judge (stage-5)

Scores: 4/3/3/4/2 = 3.2
Verdict: HELD
Largest discrepancy: merged-complex outline overstates the ell schoolhouse, so the too-big cap stands despite the tightened plinth
footprintProblem: too-big

Ell clapboard school with steepened roofs, taller narrower belfry with arched openings and hip cap, enlarged windows, porch/bay and fenestrated south walls matches the NPS photo; white clapboard texture correct and plinth tight around the schoolhouse. Candidate byte-identical to stage-5; 4,504 tris.

Method: independent z-buffered texture-aware renders of candidate.gltf (+Z/-Z/+X/-X/plan/iso, projected-bounds centred, plus zoom QA on signature spires/cornices/porches) checked against cached NPS Text/Photos in cache-tranche2-29, README stage-5 fix claims and prior JUDGE.md. Candidate verified byte-identical to rounds/stage-5.gltf for all 19. Scores are Massing/Openings/Features/Materials/Footprint-fit out of 5; PASS requires mean>=3.5, no category <3, FP>=3 and no too-big/wrong-shape cap; one-of-several is not a cap.
