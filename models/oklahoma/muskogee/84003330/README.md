---
nrhp_ref: '84003330'
name: Taft City Hall
state: oklahoma
county: muskogee
city: Taft
address: Elm and Seminole Sts.
gers_id: 3bb71c00-f774-4b10-bf1e-04b31073d91f
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: rejected nearer
  125m2; chose 47m2 matching 15x30ft, both ~10m'
lon: -95.5453961
lat: 35.76123715
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003330.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003330.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003330
sculpt: sculpt.py
anchor:
  lon: -95.5453961
  lat: 35.76123715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e83e4a36e8e257c00795b88e71e14140a794d74ae8e257c06861aaf46ee14140ef2fcc53e7e257c0092b5fe16ee1414030da3e3fe7e257c0a85e6d7b71e14140e83e4a36e8e257c00795b88e71e14140
  bbox:
  - -95.545428
  - 35.7611963
  - -95.5453642
  - 35.761278
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: rejected
    nearer 125m2; chose 47m2 matching 15x30ft, both ~10m'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003330 — Taft City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1910 one-story red-brick Taft City Hall ~15x30ft hipped composition roof plain fascia, east front single paneled door transom/screen, north two 2/2 windows rowlock sills arches, south small 1/1 grille+boarded window, west rear door.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `3bb71c00-f774-4b10-bf1e-04b31073d91f` v4, score 29.8, dist 10.2 m,
area 47 m², name None, sources Microsoft ML Buildings.
identity_held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m
Anchor = footprint ring vertex-mean (-95.54539610, 35.76123715), never the NRHP point
(-95.54531652299994, 35.76111496300007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 5.3×8.8 m block on footprint axes (u at 177.1°, front +v),
   hip roof, eave 3.4 m / total 5.4 m.
2. Openings/features: 1 front / 2 side bays over 1 floor band(s); steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.38, 0.34, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("identity/footprint held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003330 Taft City Hall
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 one-story red-brick Taft City Hall ~15x30ft hipped composition roof plain fascia, east front single paneled door transom/screen, north two 2/2 windows rowlock sills arches, south small 1/1 grille+boarded window, west rear door. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed o Model: 1. Massing: footprint-rooted 5.3×8.8 m block on footprint axes (u at 177.1°, front +v), hip roof, eave 3.4 m / total 5.4 m. 2. Openings/features: 1 front / 2 side bays over 1 floor band(s); steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.38, 0.34, 1], water table, bands; lettering/signage t Match: score 29.8, dist 10.2 m, area 47 m², name None, sources Microsoft ML Buildings. identity_held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m Anchor = footprint ring vertex-mean (-95.54539610, 35.76123715), never the NRHP point (-95.54531652299994, 35.76111496300007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected nearer 125m2; chose 47m2 matching 15x30ft, both ~10m
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910 one-story red-brick Taft City Hall ~15x30ft hipped composition roof plain fascia, east front single paneled door transom/screen, north two 2/2 windows rowlock sills arches, south small 1/1 grille+boarded window, west rear door. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo Stage-5 fix components: fallback (evidence-supported: fallback; unsupported/generic: none); triangles 202->208, bbox [6.6, 5.4, 10.5]->[6.6, 5.4, 10.5] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
