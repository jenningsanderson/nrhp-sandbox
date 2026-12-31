---
nrhp_ref: 03000691
name: Schmidt, Albert, House and Studio
state: new-mexico
county: santa_fe
city: Tesuque
address: 1505 A and B Bishop's Lodge Rd.
gers_id: e6d2e9c6-30bf-40f5-a426-2601ff093eb0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.924651775
lat: 35.75594279375
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000691
sculpt: sculpt.py
anchor:
  lon: -105.924651775
  lat: 35.75594279375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000e59d43192a7b5ac0f64201dbc1e04140324ff8b62a7b5ac0a3cedc43c2e04140c1adbb792a7b5ac0a8154b36c3e04140b86812062f7b5ac00612143fc6e041402f3d505d2f7b5ac0a73d25e7c4e041400b05114e307b5ac0b32d5e87c5e0414023ff27da307b5ac06682e15cc3e0414082c5e1cc2f7b5ac0fc5b5da9c2e041401124a58f2f7b5ac001a3cb9bc3e0414077ef4d782e7b5ac0f07f91e1c2e04140e28b9bbf2e7b5ac02ccc8cc8c1e04140e31b0a9f2d7b5ac074ac9c07c1e04140429a0c222d7b5ac0baf605f4c2e04140b4a041542b7b5ac0c79052bfc1e0414043ce56b92b7b5ac09e17dd30c0e04140ea7184b12a7b5ac01baf8a81bfe04140e59d43192a7b5ac0f64201dbc1e04140
  bbox:
  - -105.9248567
  - 35.7558443
  - -105.9244445
  - 35.75605
publishable: false
footprint_problem: merged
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
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000691 — Schmidt, Albert, House and Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1922 adobe main house, c.1928 adobe addition west, one-story Pueblo Revival U-plan on creek-stone foundation, long enclosed portal across south facade, rounded parapet, irregular multi-light wood casements with large wood lintels, warm brown stucco; two-story adobe studio behind main house, three-bay creek-stone garage SE (not modelled). Photos 1-3 viewed (exteriors, parapet, casements).

Nomination availability: Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `e6d2e9c6-30bf-40f5-a426-2601ff093eb0` v4, score 25.3, dist 14.7 m,
area 340 m², sources Microsoft ML Buildings.
REASSIGNED: top candidate fff857d5 (32m2, 7.5x4.2m fragment, 4.3m, score 35.7) rejected as too small for house+studio; chosen second candidate e6d2e9c6, 340m2, 14.7m, score 25.3, long main-house mass plus SE studio block in one trace, south of Bishop's Lodge Rd as documented. Assumptive nearest plausible; anchor unverified.
Anchor = footprint ring vertex-mean (-105.924651775, 35.75594279375), never the NRHP point
(-105.92431131199999, 35.75585363000005).

## Model / stages / palette / heights

1. Massing: One-story main house plus two-story studio block. Envelope 32.5×12.6 m at 162° in footprint frame, centre offset (-0.2,-1.5) from anchor.
2. Openings/features: Irregular casements, south portal door.
3. Refinement: Portal posts/roof, chimneys, lintel-scale openings.

Heights eave 3.6 m / total 4.1 m: One-story main house / two-story studio from Section 7; no Overture height.
Gaps/inference: U-plan courtyard and enclosed-portal glazing simplified; garage omitted; studio block position within merged trace approximate.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Enclosed south portal as a real U-plan arm (outer wall, casements, tying roof), creek-stone foundation band, rounded parapet mass on house and studio, large wood lintels, studio upper casements; pale flat roof.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: house/studio junction pier, studio stone base + lower/upper casements and chimney, portal glazing mullions and U-court edge, stepped west-addition parapet; merged trace identity still assumptive.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 03000691 Schmidt, Albert, House and Studio (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`03000691-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3.5/3/2.5/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: U-plan/enclosed south portal lost; house+studio merged in one assumptive ML trace
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Long one-story house plus taller studio block and a south portal strip are present, warm-brown wall texture fits. But the U-plan, rounded parapet, creek-stone foundation and irregular multi-light casements with big lintels do not read; chosen trace (340 m2, 14.7 m, score 25.3) is a reassignment after rejecting a 32 m2 fragment, anchor unverified.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. Enclosed south portal/U arm, creek-stone foundation, rounded parapet mass and lintels now visible (az305/125), warm-brown wall explicit. House+studio still one assumptive merged ML trace; openings sparse.
Re-judge scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged assumptive house+studio footprint; U-plan identity unproven
footprintProblem: merged

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Junction pier, studio stone base/casements/chimney, portal mullions and stepped west parapet now separate house/studio (az125/305), but portal elements float/detach at az305 and merged ML trace identity remains assumptive.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Merged assumptive house+studio footprint; U-plan identity unproven
footprintProblem: merged
