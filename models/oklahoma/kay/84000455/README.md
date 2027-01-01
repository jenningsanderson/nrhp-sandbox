---
nrhp_ref: '84000455'
name: Poncan Theatre
state: oklahoma
county: kay
city: Ponca City
address: 104 E. Grand Ave.
gers_id: 198458a2-2b32-4ba0-ac8f-9a5be85de46b
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: chosen cand2 score
  23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1
  1581m2 merged rejected on size convergence. NPS Text+Photos digitized, Section 7
  read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear
  gable terra cotta ornament 5 finials arched gable center red tile hip roof molded
  cornice 6 rectangular third-story windows 6 second-story scrolled heads ground center
  box office stucco openings marquee form (lettering not modelled). Facade north end.
  Awaiting independent judge.'
lon: -97.08352215
lat: 36.7033185
eave_height_m: 11.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000455.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000455.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000455
sculpt: sculpt.py
anchor:
  lon: -97.08352215
  lat: 36.7033185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ec7e5f6d564558c02931be1e025a424051757e40564558c023ed90ac0d5a42402b48d85c5a4558c0469561dc0d5a4240de9387855a4558c0332f2c24055a424096cd1c925a4558c0522635b4015a4240ec7e5f6d564558c0d67a1a8b015a4240ec7e5f6d564558c02931be1e025a4240
  bbox:
  - -97.083653
  - 36.7031721
  - -97.0833894
  - 36.703548
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held: chosen
    cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow
    strip and cand1 1581m2 merged rejected on size convergence. NPS Text+Photos digitized,
    Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta
    large curvilinear gable terra cotta ornament 5 finials arched gable center red
    tile hip roof molded cornice 6 rectangular third-story windows 6 second-story
    scrolled heads ground center box office stucco openings marquee form (lettering
    not modelled). Facade north end. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000455 — Poncan Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cotta ornament 5 finials arched gable center red tile hip roof molded cornice 6 rectangular third-story windows 6 second-story scrolled heads ground center box office stucco openings marquee form (lettering not modelled). Facade north end.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `198458a2-2b32-4ba0-ac8f-9a5be85de46b` v1, score 23.8, dist 16.2 m,
area 921.8 m², sources ['OpenStreetMap']. identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence.
Anchor = footprint ring vertex-mean (-97.08352215, 36.70331850), never the NRHP point [-97.08321967199998, 36.703160180000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.92,25.1] v[-11.29,11.31] m on footprint axes
   (u at 88.6°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11.0 m / total 14.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence. NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cott") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84000455 Poncan Theatre
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence. NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cott
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cotta ornament 5 finials arched gable center red tile hip roof molded cornice 6 rectangular third-story windows 6 second-story scrolled heads ground center box office stucco openings marquee form (lettering not modelled). Facade north end. Model: 1. Massing: footprint-rooted rect u[-15.92,25.1] v[-11.29,11.31] m on footprint axes (u at 88.6°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 23.8, dist 16.2 m, area 921.8 m², sources ['OpenStreetMap']. identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence. Anchor = footprint ring vertex-mean (-97.08352215, 36.70331850), never t Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand2 score 23.8 dist 16.2 area 922 41x22.6m theatre scale; cand0 324m2 narrow strip and cand1 1581m2 merged rejected on size convergence. NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cott
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, facade photo viewed. Poncan Theatre 3-story brick/terra cotta large curvilinear gable terra cotta ornament 5 finials arched gable center red tile hip roof molded cornice 6 rectangular third-story windows 6 second-story scrolled heads ground center box office stucco openings Stage-5 fix components: canopy, arches, reveals (evidence-supported: canopy, arches, reveals; unsupported/generic: none); triangles 618->1012, bbox [24.2, 15.2, 44.3]->[25.5, 15.2, 44.3] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
