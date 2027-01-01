---
nrhp_ref: 07000910
name: Tonkawa Lodge No. 157 A.F. & A.M.
state: oklahoma
county: kay
city: Tonkawa
address: 112 N. 7th St.
gers_id: ebf2a87e-d969-4a5e-bf73-e68ffcb2efb8
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: chosen cand1 score
  34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected
  as partial/neighbour footprints on size convergence. NPS Text+Photos digitized,
  Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival
  lodge, ceramic tile hipped roof, T plan, front 1-story cross member with U balcony/roof
  garden stone balustrade, central entry fanlight, limestone water table, 6/6-8/8-4/4
  wood windows stone surrounds, broad eaves double brackets, 3 brick chimneys. West
  front. Awaiting independent judge.'
lon: -97.3083311
lat: 36.67904883
eave_height_m: 8.0
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000910
sculpt: sculpt.py
anchor:
  lon: -97.3083311
  lat: 36.67904883
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000aa8317d8be5358c0b3e66ca6e7564240016c4084b85358c0a7dc8ebae7564240d1e7a38cb85358c0a47cf77dee5642407bff7ae0be5358c04546ac6aee564240aa8317d8be5358c0b3e66ca6e7564240
  bbox:
  - -97.3085252
  - 36.6789444
  - -97.308137
  - 36.6791532
publishable: false
footprint_problem: none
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
    cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2
    strips rejected as partial/neighbour footprints on size convergence. NPS Text+Photos
    digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical
    Revival lodge, ceramic tile hipped roof, T plan, front 1-story cross member with
    U balcony/roof garden stone balustrade, central entry fanlight, limestone water
    table, 6/6-8/8-4/4 wood windows stone surrounds, broad eaves double brackets,
    3 brick chimneys. West front. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000910 — Tonkawa Lodge No. 157 A.F. & A.M.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic tile hipped roof, T plan, front 1-story cross member with U balcony/roof garden stone balustrade, central entry fanlight, limestone water table, 6/6-8/8-4/4 wood windows stone surrounds, broad eaves double brackets, 3 brick chimneys. West front.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `ebf2a87e-d969-4a5e-bf73-e68ffcb2efb8` v4, score 34.3, dist 5.7 m,
area 786.9 m², sources ['Microsoft ML Buildings']. identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence.
Anchor = footprint ring vertex-mean (-97.30833110, 36.67904883), never the NRHP point [-97.30807487699997, 36.67907519700003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17.24,17.24] v[-11.41,11.42] m on footprint axes
   (u at 0.4°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 8.0 m / total 10.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band; cornice/parapet cap band with dentil/bracket course; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic t") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 07000910 Tonkawa Lodge No. 157 A.F. & A.M.
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic t
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic tile hipped roof, T plan, front 1-story cross member with U balcony/roof garden stone balustrade, central entry fanlight, limestone water table, 6/6-8/8-4/4 wood windows stone surrounds, broad eaves double brackets, 3 brick chimneys. West front. Model: 1. Massing: footprint-rooted rect u[-17.24,17.24] v[-11.41,11.42] m on footprint axes (u at 0.4°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 34.3, dist 5.7 m, area 786.9 m², sources ['Microsoft ML Buildings']. identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence. Anchor = footprint ring vertex-mean (-97.30833110, 3 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: chosen cand1 score 34.3 dist 5.7 area 787 34.5x22.8m T-scale; cand0 38.0/492m2 and cand2 strips rejected as partial/neighbour footprints on size convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic t
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. 1924-25 red brick 2-story+basement Classical Revival lodge, ceramic tile hipped roof, T plan, front 1-story cross member with U balcony/roof garden stone balustrade, central entry fanlight, limestone water table, 6/6-8/8-4/4 wood windows stone surrounds, broad Stage-5 fix components: balcony, cornice_dentil, arches (evidence-supported: balcony, cornice_dentil, arches; unsupported/generic: none); triangles 694->1236, bbox [36.2, 11.2, 24.0]->[36.2, 11.2, 24.0] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
