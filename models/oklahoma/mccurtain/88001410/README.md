---
nrhp_ref: '88001410'
name: Valliant School Gymnasium--Auditorium
state: oklahoma
county: mccurtain
city: Valliant
address: Wilbor and Lucas Sts.
gers_id: cebb4f79-b935-48ce-838a-b44c06afd0b5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.08776217
lat: 34.004382
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001410.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001410.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001410
sculpt: sculpt.py
anchor:
  lon: -95.08776217
  lat: 34.004382
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000054e57b46a2c557c04f8afb34930041408fa1084ea2c557c077da1a118c0041407c24ca8399c557c09b26c7f88b0041400bc8a87c99c557c073d6a71c9300414054e57b46a2c557c04f8afb3493004140
  bbox:
  - -95.0880313
  - 34.0042716
  - -95.0874931
  - 34.0044924
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001410 — Valliant School Gymnasium--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936-37 Valliant gym/auditorium 160x76 ft single-story high-ceiling undressed uncoursed multicolor native stone, flat-to-arched roof with parapets, pilasters, friezes of different stone, continuous concrete lintels, metal casements, three double recessed frontal doors, art-deco roof extensions/porch covers. Photos viewed.

## Match decision

Chosen GERS `cebb4f79-b935-48ce-838a-b44c06afd0b5` v4, score 90.0, dist 0.0 m,
area 1192.5 m², sources Microsoft ML Buildings. score90 point-in area1192m2 49.5x24.1 fits 160x76ft; margin large.
Anchor = footprint ring vertex-mean (-95.08776217, 34.004382), never the NRHP point
(-95.08786919899995, 34.004378546000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 48.8×23.2 m block on footprint axes
   (u at 0°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): replaced pitched slab with segmented arched roof, enlarged three recessed frontal doors with frames and individual porch covers, stronger pilasters and stone frieze band.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 6.4 m / total 8.6 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 88001410 Valliant School Gymnasium--Auditorium
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/4 = 2.8
Verdict: HELD
Largest discrepancy: flat-to-arched roof renders as a dark pitched slab and three recessed frontal doors, pilasters, stone friezes and art-deco porch covers barely read
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long single-story gym block fits 160x76ft footprint (score 90) and multicolor stone is suggested by tan walls, but metal casements are sparse in render and continuous lintels/parapets weak.
Regression/detail check: Windows regular, no spurious dormers/chimney; parapet/frieze detail under-modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: flat-to-arched roof renders as a dark pitched slab and three recessed frontal doors, pilasters, stone friezes and art-deco porch covers barely read
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (replaced pitched slab with segmented arched roof, enlarged three recessed frontal doors with frames and individual porch covers, stronger pilasters and stone frieze band). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
