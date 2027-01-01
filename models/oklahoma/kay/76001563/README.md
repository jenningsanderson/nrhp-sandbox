---
nrhp_ref: '76001563'
name: Electric Park Pavilion
state: oklahoma
county: kay
city: Blackwell
address: 300 S. Main
gers_id: 70dda86d-cd7b-4567-8f63-373ecd1ffdc5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.28204205
lat: 36.8016765
eave_height_m: 6.5
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001563
sculpt: sculpt.py
anchor:
  lon: -97.28204205
  lat: 36.8016765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006f7e688b105258c0a90c88b59d6642402140e147105258c03ecc5eb69d664240f2a43b3e105258c00820b5899366424013f06b24095258c0a9177c9a93664240ef8cb62a095258c0407caa549a664240cb0f5ce5095258c016fdfc529a66424078280af4095258c09748b3c3a9664240c898bb96105258c08b10c3b3a96642406f7e688b105258c0a90c88b59d664240
  bbox:
  - -97.2822625
  - 36.8013775
  - -97.281808
  - 36.8020558
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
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

# 76001563 — Electric Park Pavilion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, night photos viewed. 1912-13 Spanish Electric Park Pavilion brick/stucco main ~80x160ft rear addition 40x60ft kitchen ribbed dome center arched openings arcade wall-top lighting; long low pavilion central dome arched bays.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `70dda86d-cd7b-4567-8f63-373ecd1ffdc5` v4, score 90.0, dist 0.0 m,
area 2740.5 m², sources ['Microsoft ML Buildings']. score 90 point-in area 2740 merged/too-big vs main+addition ~1411m2; pavilion+dome modelled inside rect subset. identity merged flag.
Anchor = footprint ring vertex-mean (-97.28204205, 36.80167650), never the NRHP point [-97.28204440199994, 36.801649362000035].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-41.83,32.95] v[-19.4,20.67] m on footprint axes
   (u at -89.7°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.5 m / total 13.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("footprint too-big:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 76001563 Electric Park Pavilion
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-big:
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, night photos viewed. 1912-13 Spanish Electric Park Pavilion brick/stucco main ~80x160ft rear addition 40x60ft kitchen ribbed dome center arched openings arcade wall-top lighting; long low pavilion central dome arched bays. Model: 1. Massing: footprint-rooted rect u[-41.83,32.95] v[-19.4,20.67] m on footprint axes (u at -89.7°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 2740.5 m², sources ['Microsoft ML Buildings']. score 90 point-in area 2740 merged/too-big vs main+addition ~1411m2; pavilion+dome modelled inside rect subset. identity merged flag. Anchor = footprint ring vertex-mean (-97.28204205, 36.80167650), never the NRHP point [-97 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-big:
footprintProblem: too-big
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, night photos viewed. 1912-13 Spanish Electric Park Pavilion brick/stucco main ~80x160ft rear addition 40x60ft kitchen ribbed dome center arched openings arcade wall-top lighting; long low pavilion central dome arched bays. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially Stage-5 fix components: arch (evidence-supported: arch; unsupported/generic: none); triangles 788->826, bbox [40.6, 14.6, 65.3]->[40.6, 14.6, 65.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
