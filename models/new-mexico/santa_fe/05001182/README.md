---
nrhp_ref: 05001182
name: Kelly, Daniel T., House
state: new-mexico
county: santa_fe
city: Santa Fe
address: 531 E. Palace Ave.
gers_id: b3af50c0-7b04-45df-abe9-7c3eb03e8386
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.92924764347826
lat: 35.68723413913044
eave_height_m: 3.8
total_height_m: 4.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001182
sculpt: sculpt.py
anchor:
  lon: -105.92924764347826
  lat: 35.68723413913044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000018000000f82a4366787b5ac0878ca262f7d741409f724c16777b5ac00196a652fdd741401c919499777b5ac03d80457efdd741409393e414787b5ac0f5296cabfed74140810e4e9f787b5ac0c092ab58fcd741403f1fc07d787b5ac0d8a66730fcd741402d8320f6787b5ac0cdbc6603fad7414003a5b272797b5ac069c9e369f9d7414057ba1688797b5ac063f20698f9d74140d9ac9fa37a7b5ac0fe18294af8d74140f7f35c957a7b5ac03474a213f8d741409da85b2c7b7b5ac010429b77f7d74140a4c7ef6d7a7b5ac0171fb0bcf5d7414033b385d6797b5ac0d05e7d3cf4d74140c741ae797a7b5ac0a8eb3f21f1d741405d1ec6ff787b5ac0cc519154f0d741400aad3da2787b5ac07eae111cf2d7414069143713787b5ac01917b3caf1d741402ea0617b777b5ac0e2f7808af4d741401c919499777b5ac083ef479bf4d74140ff7a8505777b5ac00c2f771cf5d74140cf520d56777b5ac03bf59210f6d74140525f3bbd777b5ac07022fab5f5d74140f82a4366787b5ac0878ca262f7d74140
  bbox:
  - -105.9293929
  - 35.6870218
  - -105.9291395
  - 35.6874594
publishable: false
footprint_problem: offset
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001182 — Kelly, Daniel T., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

One-story flat-roof Territorial Revival house, Meem additions 1925-29, roughly H-shaped footprint, U-shaped front enclosing flagstone terrace, recessed central solar wall with three pairs of ten-light French doors between masonry piers behind four-bay post-corbel-beam framework, solid front door in fourth bay, set back 150ft from E Palace Ave behind masonry garden wall. Photos 1-3,5 viewed (wall/garden, house through trees).

Nomination availability: Text digitized and read (Section 7); Photos digitized and viewed. Mapillary not used.

## Match decision

Chosen GERS `b3af50c0-7b04-45df-abe9-7c3eb03e8386` v2, score 24.2, dist 15.8 m,
area 496 m², sources OpenStreetMap, Microsoft ML Buildings.
REASSIGNED: top candidate be525b4d (54m2 fragment, 4.9m, score 35.1) rejected as a fragment/auxiliary; chosen second b3af50c0, 496m2, 15.8m, score 24.2, long H-plan mass north of E Palace Ave. Assumptive; anchor unverified.
Anchor = footprint ring vertex-mean (-105.92924764347826, 35.68723413913044), never the NRHP point
(-105.92947745599997, 35.68737355800005).

## Model / stages / palette / heights

1. Massing: H-plan five-volume one-story massing. Envelope 19.7×41.6 m at 180° in footprint frame, centre offset (1.7,-0.7) from anchor.
2. Openings/features: French-door solar wall and casements.
3. Refinement: Four-bay portal framework, coping band, chimneys.

Heights eave 3.8 m / total 4.3 m: One-story from Section 7; Overture height 4.31m consistent with parapet.
Gaps/inference: H-plan approximated with five stepped volumes; terrace/garden wall not modelled; auxiliary buildings omitted.

## Stage 5 fix (judge round)

Candidate is now `rounds/stage-5.gltf` (= `candidate.gltf`), addressing the
independent judge's largest discrepancy. Removed detached portal strip; rebuilt U-shaped flagstone terrace court with garden wall, recessed solar wall with three French-door pairs plus solid fourth-bay door on the actual centre face, four-bay post-corbel-beam framework at scale, parapet mass on front wings.
Materials: `write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5)`,
so every material carries an explicit `baseColorFactor` (wall no longer
texture-only). FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting
independent re-judge; no scores claimed here.

## Stage 6 fix (judge round)

Candidate is now `rounds/stage-6.gltf` (= `candidate.gltf`), addressing the
stage-5 judge's largest discrepancy: H crossbar demoted below wings, inner U-court windows/return piers, full flagstone terrace + garden wall with gate gap, thicker solar-wall posts; reassigned trace still assumptive.
Materials: `stage=6` with explicit `baseColorFactor` written for every
material (wall/roof/trim/accent = WALL/ROOF/TRIM/ACCENT in `sculpt.py`).
FOOTPRINTS, anchor and GERS unchanged. Status held, awaiting independent
re-judge; no scores claimed here.

## Judge reviews

# Independent judge — 05001182 Kelly, Daniel T., House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`05001182-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: H-plan/U-shaped terrace and French-door solar wall are lost under undifferentiated roof slabs
footprintProblem: offset

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Reassigned 496 m2 trace (15.8 m, score 24.2) after rejecting a fragment; identity assumptive. Render is a long low slab complex: the flagstone terrace court, four-bay post-corbel framework, three pairs of ten-light French doors and garden wall setting do not read.

## Re-judge (stage 5)
Candidate == stage-5; render vs contact photos. U terrace court, recessed French-door solar wall and four-bay post-corbel framework now read (az305); detached strip gone. Reassigned/assumptive trace and overlapping roof slabs still flatten H-plan.
Re-judge scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Assumptive reassigned footprint; H-plan still reads as overlapping slabs
footprintProblem: offset

## Re-judge (stage 6)
Candidate == stage-6; render vs contact photos. Demoted crossbar, inner-court windows/piers, terrace/garden wall and thicker solar posts added, but overlapping roof slabs/spikes and floating inner windows still flatten H-plan (az125/305); reassigned trace assumptive.
Re-judge scores: 3/3/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Assumptive reassigned footprint; H-plan reads as overlapping slabs
footprintProblem: offset
