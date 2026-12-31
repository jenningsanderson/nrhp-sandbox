---
nrhp_ref: '79003775'
name: Cook-Bateman Farm
state: rhode-island
county: Newport
city: Tiverton
address: Fogland and Puncatest Neck Rds.
gers_id: 8f4a7d96-6eb7-4711-a45e-d49ae726c9d4
overture_version: 2
status: finished
lon: -71.2042928
lat: 41.5545478
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003775.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003775.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003775
sculpt: sculpt.py
anchor:
  lon: -71.2042928
  lat: 41.5545478
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bb0f406a13cd51c00873bb97fbc64440af7b2b1213cd51c0b4b0a71dfec644402b69c53714cd51c0a702ee79fec644402b4f20ec14cd51c0fe2c9622f9c6444009e1d1c611cd51c034a2b437f8c644402dd1596611cd51c062bebc00fbc64440bb0f406a13cd51c00873bb97fbc64440
  bbox:
  - -71.204402
  - 41.55445
  - -71.204187
  - 41.554641
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: 9f9f54e9-9fff-4553-a65d-8f14c2246b21
  rejudge_agent: 8cd97490-0ed8-468f-96bc-99ca23cbba1b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79003775 — Cook-Bateman Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (judge fix round; candidate = stage-5).
Stage-5 = candidate, verified by rerun exit 0, sha256[:16] 7c8e973ca6a59499.
Facade render `render-facade.png` (z-buffer, photo viewpoint) compared
with nomination photos; `render.png` is the same stage-5 facade render.
**Stage-5 fix round applied; awaiting independent re-judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Mid-18th-century farmhouse, two-story plus attic clapboarded, five bays wide, central entry south front, high mansard roof c.1870 covering main block and narrower north kitchen ell; south entry porch from panelled frontispiece with door+sidelights, steep hipped porch roof, four baluster posts, three arched bays, rail/seats; all windows 6/6, second floor to Victorian cornice with straight lintels, ground splayed lintels; west facade pilastered pedimented door surround, paired interior chimneys c.1870. Photo1 from southwest: grey clapboard, shingled mansard, gabled dormers (3 south), white trim, arched porch. Outbuildings/barn not modelled (main house only).

## Match decision

Stored candidates ZERO (parcel polygon point in fields). Pool rematch: rejected nearest e979d888 area1173m2 164.7m (merged/modern-scale) and west cluster; reassigned 8f4a7d96 v2 area208.3m2, centroid 5m from published coordinates 41.5545,-71.2043, L-plan main block+north ell matching text, 298.1m from parcel point. Provisional reassignment, one-of-several farm buildings.
Chosen GERS 8f4a7d96-6eb7-4711-a45e-d49ae726c9d4 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.20429283, 41.55454783), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Eave 6.4m/mansard top 10.4m from two-story plus attic high mansard text+photo; Overture h4.74 rejected as too low.
5. Stage-5 judge fixes: true two-pitch mansard lofted through inset rectangles on main block and north ell (was plain gable), three actually-arched porch bays (segmented arch spandrel + proud arch band) on baluster-shaped posts, panelled frontispiece with sidelights, dormers cut to evidenced count (3 south/3 west/2 north + ell north), splayed ground-floor vs straight second-floor lintels, pilastered pedimented west door, proud 6/6 sash with glazing bars, valid clapboard texture. Identity/footprint/anchor unchanged (one-of-several retained).
Gaps/inference: unseen elevations follow documented rhythm (labelled
inference where fenestrated without photo evidence); fine ornament is
proud bands/blocks/strips at signature scale. Held, publishable false,
awaiting independent re-judge.

## Judge reviews

# JUDGE — 79003775 Cook-Bateman Farm (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 3/4/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: High mansard roof rendered as plain gable; three arched porch bays have no arches
footprintProblem: one-of-several

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate = stage-3 (bc46faad…); README + Section 7/photos read; own z-buffer renders vs photos. Judge did not sculpt this.

Identity: strong convergence — centroid 5 m from published coordinates, L-plan main + narrower north ell, 208.3 m2; 1,173 m2 merged/modern nearest and west cluster rejected with reasons. One-of-several farm buildings, but barn/successor risk low given coordinate+plan+size agreement.
Massing/openings/features: five-bay south front, central door, 3 south dormers, paired chimneys, regular sash, west door present. Mansard is a straight gable (noted approximation); porch is columns+rail+hip roof without signature arched bays; north/west dormer counts (3+4) exceed photo evidence.
Materials/footprint: explicit grey clapboard/shingle roof/white trim matches photo; lintel differentiation absent. Plan inset credible.
Stage-5 fix list: (1) true two-pitch mansard main+ell; (2) arched porch openings, baluster posts; (3) dormers to evidenced count; (4) splayed vs straight lintels.

## Independent re-judge — stage-5
Re-judge scores: 3.5/4/3.5/3.5/3.5 = 3.60 (massing/openings/features/materials/footprint)
Verdict: PASS
Largest discrepancy: North ell east/north walls largely blank and paired chimneys stunted grey stubs vs tall stacks in photo 1
footprintProblem: one-of-several

Method: candidate = stage-5 verified sha256 7c8e973ca6a59499… (identical hashes); README stage-5 notes checked against own z-buffer facade renders (az 0/90/180/270, low + elevated) vs nomination photos/text and stage-3 for regression. Judge did not sculpt or fix this.
Massing/features: stage-5 fix is real — true two-pitch mansard with curved/hipped ends now covers main block and narrower north ell, three south dormers at evidenced count, panelled frontispiece, and three actually-arched porch bays on posts with rail/seats read clearly at low elevation; pilastered pedimented west door present. No regression vs stage-3. Mansard upper slope is somewhat domed and chimneys barely clear the ridge.
Openings/materials: regular proud 6/6 sash with glazing bars, splayed ground vs straight upper lintels, five-bay south front and west rhythm match photo 1; grey clapboard/shingle mansard/white trim palette correct, panelized walls. Blank ell walls are the main openings gap.
Identity/footprint: no new evidence; strong coordinate/plan/size convergence within the farm complex retained, one-of-several retained, FP 3.5.
