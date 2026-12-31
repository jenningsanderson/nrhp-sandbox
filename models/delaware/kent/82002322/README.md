---
nrhp_ref: '82002322'
name: Milford New Century Club
state: delaware
county: kent
city: Milford
address: 6 S. Church Ave.
gers_id: 685d6534-89c7-4f7a-980e-d6551b9a10b0
overture_version: 2
status: held
lon: -75.43107197777778
lat: 38.912388533333335
eave_height_m: 4.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002322
anchor:
  lon: -75.43107197777778
  lat: 38.912388533333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000095e535c096db52c0ebd10ac2cb744340057e9e5099db52c06ef8dd74cb7443407062a30799db52c0e2df0ca3c574434000ca3a7796db52c0f47810f1c5744340efa3648396db52c0f4ba8fedc6744340c0289c3894db52c0a0185932c77443404f11966794db52c0a4f732f6ca74434048ecc9b296db52c063da92b0ca74434095e535c096db52c0ebd10ac2cb744340
  bbox:
  - -75.4312326
  - 38.9122814
  - -75.4309217
  - 38.9124682
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002322 — Milford New Century Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "In plan, it is T-shaped, with a cross gable wing on the street side and the entrance on a smaller entrance wing to the south side... 1-story building with a gable roof... grooved weatherboarding with the gable being done in vertical board... cornice heads... four-over-four... brick foundation... bounded on the north and west by property of the Avenue Methodist Church." Photo: entrance wing foreground, cross gable, hall extending back, chimney.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

Top candidate chosen with reassignment of modelled portion: point-in-footprint, score 90.0, dist 0.0 m, area 422.3 m2, height 4.36 m. FOOTPRINT PROBLEM: merged with Avenue Methodist Church — west block (u -14.4..1.9) is the church named as bounding the lot north/west and is NOT modelled; east T block (u 1.4..13.4, ~150 m2) is the club. Identity of east block moderately confident from street frontage + T plan + entrance south.
NRHP point [-75.43112458199994, 38.912366012000064] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4310720, 38.9123885), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porch/chimneys as documented.

Form: 1-story weatherboard T-plan hall, cross-gable street wing, south entrance wing, tall 4/4 windows, brick foundation/chimney.
Heights: eave 4.2 m, total 8.2 m. Eave 4.2 m, cross-gable ridge 7.9 m, chimney 8.2 m from Photo (1-story tall hall); Overture height 4.36 m near eave, not total.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Merged footprint split inferred; entrance-wing depth partly outside outline south; north windows inferred; anchor unverified.

## Stage 5 fix (KF12)
Removed oversized pale foundation slab filling merged church lot; tight dark brick-foundation plinths under each T volume only. Removed inferred street-gable trim block (silhouette defect); chimney now mid-tone brick (roof mat) not near-black; added regular dark shutters to hall south windows (photo). Regression: window rhythm/silhouette unchanged otherwise. Rendered candidate (both azimuths) and viewed; candidate == rounds/stage-5.gltf. Merged-footprint split/anchor remain inferred/unverified.

## Judge reviews

# Judge — 82002322 Milford New Century Club (separate critical judge KJ11, did not sculpt)
Final scores: 3.5/3.5/2.5/3.0/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Modelled club sits on an oversized pale foundation slab extending well beyond its walls, because the footprint is merged with the Avenue Methodist Church and only the inferred east T-block is modelled.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps). Pass bar: mean >=3.5, none <3, footprint >=3. Evidence: README+sculpt.py, cache-K6 nomination Text K-1691 + Photo, fresh render of candidate.gltf via pipeline/render_gltf_png.py.
Justification: Massing/roof 3.5 — one-story T-plan with cross-gable street wing, hall stem and smaller south entrance wing matches Sec.7/photo in kind, though the cross wing dominates the hall and roofs are plain steep gables. Openings/bays 3.5 — tall regular 4/4-type windows on street/south/north walls and south entrance door are correctly placed; shutters visible in the photo and cornice heads are missing, and north/west counts are inferred. Features 2.5 — cornice bands, steps and ridge chimney present, but vertical-board gables, bargeboard classical motifs and cornice heads are not differentiated, and an inferred trim block is stuck on the street gable as a silhouette defect. Materials/color 3.0 — pale weatherboard is right, but brick foundation renders as a pale slab and the chimney is near-black accent rather than brick. Footprint fit 2.5 — 422.3 m2 outline merges club with the church bounding the lot north/west; the east-block split is inferred, the entrance wing extends partly outside the outline, and the foundation plinth fills ground the building does not. Regularity/regression: window rhythm is regular; added gable block is complexity without evidence.
Identity: moderately confident — point-in-footprint at 6 S. Church Ave. with T-plan, street cross-gable and south entrance matching the photo, but the merged church footprint means the modelled portion's exact extent is inferred, not verified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Footprint remains merged with Avenue Methodist Church, so the modelled east T-block extent is inferred, not verified.
footprintProblem: merged
Justification: Candidate == rounds/stage-5.gltf (md5 verified), rendered and compared with cache-K6 text/photo. Stage-5 fix addressed the prior largest discrepancy in the model itself: oversized pale slab removed for tight dark brick-foundation plinths under each T volume, inferred street-gable trim block removed, chimney now mid-tone brick, regular dark shutters added to hall south windows. Massing/roof 3.5: 1-storey T-plan, cross-gable street wing, hall stem, south entrance wing per Sec.7/photo, cross wing still dominates. Openings 3.5: tall regular 4/4-type windows, south entrance; north counts inferred. Features 3.0: cornice bands, steps, chimney, shutters present, but vertical-board gables, bargeboard motifs and cornice heads still not differentiated. Materials 3.5: pale weatherboard, brick foundation/chimney now read correctly. Footprint 3.0: slab defect fixed, but 422.3m2 merged outline and inferred split (entrance wing partly outside) cap fit. Regression: window rhythm regular, silhouette trim defect removed, no new complexity. Identity: moderately confident (point-in-footprint, T-plan/street cross-gable/south entrance match photo; exact extent inferred).
