---
nrhp_ref: '100004821'
name: Co-op Gas & Supply Company
state: idaho
county: bonner
city: Sandpoint
address: 524 West Church St.
gers_id: 4dbecc1b-17d5-4b5f-b678-6678f731770b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.554935439
lat: 48.2742784
eave_height_m: 7.2
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004821.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004821.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004821
sculpt: sculpt.py
anchor:
  lon: -116.554935439
  lat: 48.2742784
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000eb7c2e0986235dc0b67b5e961b2348405070b1a286235dc0290f666e192348406ed113e085235dc0e1bec40e19234840f79d150786235dc0cac4ad821823484057c0f34185235dc059f55e2118234840bc12375d85235dc0e82510c017234840f81cb34783235dc0eee87fb916234840b142db7b82235dc0a6ba809719234840f995181582235dc02f14556419234840f482f4b97f235dc0a759a0dd21234840ac5791d181235dc0365607e52223484046a68d3482235dc01e4883802123484040e6b97482235dc0a1f88c9f212348406fd74b5384235dc00a945ee51a23484004dc3d8a84235dc0a58636001b2348408d63247b84235dc004eb93371b234840c8050c3785235dc0f83cda931b234840a4b95f4f85235dc057e9ee3a1b234840eb7c2e0986235dc0b67b5e961b234840
  bbox:
  - -116.5550925
  - 48.274131
  - -116.5546708
  - 48.2745024
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004821 — Co-op Gas & Supply Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Co-op Gas & Supply (Idaho SHPO nomination; NPS pdfhost placeholder): 1943 grain elevator + feed warehouse, L-shaped footprint, four-level square elevator shaft south terminating in steeply pitched gable E-W ridge, shed roofs at shaft base with gabled projections, truck drive-through/scales with large sliding doors, office shed, two-story warehouse north with shallow gable N-S ridge, narrow eaves, west loading dock, east loading doors, wood frame horizontal siding, metal roof. SHPO photos viewed are interior truss/second floor; exterior form from Section 7.

## Match decision

Top candidate score 115.5 point-in + polygon-overlap 0.85, area 511.5m2, height 8.8m in Overture (elevator modelled taller per four-level description). Rejected western/southern neighbours.
Match confidence: high. Chosen GERS 4dbecc1b-17d5-4b5f-b678-6678f731770b v2, score 115.5, dist 0.0m, area 511.5m2, evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 0.85 of footprint'].
Anchor = footprint ring vertex-mean (-116.554935439, 48.274278400), never the NRHP point [-116.55486049999998, 48.27430500000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.9x19.4 m model on footprint axes (u at 69.6°, centre offset 6.4,-1.3 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.2 m / total 15.5 m from nomination form, documented dimensions and photo proportion.
Wall [0.78, 0.74, 0.68, 1], roof [0.5, 0.5, 0.48, 1], accent [0.62, 0.58, 0.52, 1], texture clapboard.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. all openings seated on their own mass faces, shallow warehouse gable, steep elevator gable, drive-through sliding doors, office shed, west dock/canopy. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Warehouse roof made a shallow gable along the long axis (was steep broad span); drive-through opening full-height/dark with parted sliding doors and rear exit opening; warehouse sliding door enlarged; all openings seated on their mass faces. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 100004821 Co-op Gas & Supply Company

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: Detached floating windows clear of the warehouse wall and hipped warehouse roof instead of shallow N-S gable; drive-through, sliding doors and loading dock weak
footprintProblem: none

Four-level elevator shaft with steep gable and L-shaped complex are recognisable from Section 7 (cache photos are interior only), but multiple openings float off the building in every rotation and shed/office/dock elements are fragmentary.

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: Openings now seated and elevator/warehouse/dock/shed masses read vs stage-3 floating windows, but warehouse roof still steep/broad vs shallow gable and drive-through/sliding doors weak
footprintProblem: none

Final scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Shallow warehouse gable, elevator shaft and dark drive-through/sliding doors improved vs stage-5, but warehouse faces blank/sparse and dock/office elements fragmentary (cache photos interior only)
footprintProblem: none
