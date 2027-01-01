---
nrhp_ref: '100004172'
name: Ponca City Milling Company Elevator
state: oklahoma
county: kay
city: Ponca City
address: 114 W. Central Ave.
gers_id: 3b8f44ad-bd58-4659-96a7-f9f603a3d461
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held complex/fragment:
  chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator
  and cand2 merged rejected as fragments; silos/headhouse modelled at south end of
  frame, full bin field not in footprint. NPS Text digitized (Photos placeholder;
  embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling complex: 1-story
  Neo-Classical office flat roof concrete post/beam red brick infill cast stone parapet
  7 concrete columns north facade; 6-story flour mill flat roof concrete frame red
  brick; engine room; concrete grain elevator taller than mill rectangular headhouse;
  cylindrical concrete bins 4+22, second headhouse. Awaiting independent judge.'
lon: -97.08486637
lat: 36.70288185
eave_height_m: 19.0
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004172.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004172.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004172
sculpt: sculpt.py
anchor:
  lon: -97.08486637
  lat: 36.70288185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004f029b73704558c0d1eeeb1bf3594240696a7ea16c4558c06c859feef25942406f415b736c4558c0e4c4b2f4fc5942408b790c45704558c0492eff21fd5942404f029b73704558c0d1eeeb1bf3594240
  bbox:
  - -97.0849885
  - 36.7027262
  - -97.0847443
  - 36.7030375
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
    noted, iteration continues; identity_held/evidence-held: identity_held complex/fragment:
    chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south
    bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled
    at south end of frame, full bin field not in footprint. NPS Text digitized (Photos
    placeholder; embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling
    complex: 1-story Neo-Classical office flat roof concrete post/beam red brick infill
    cast stone parapet 7 concrete columns north facade; 6-story flour mill flat roof
    concrete frame red brick; engine room; concrete grain elevator taller than mill
    rectangular headhouse; cylindrical concrete bins 4+22, second headhouse. Awaiting
    independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004172 — Ponca City Milling Company Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling complex: 1-story Neo-Classical office flat roof concrete post/beam red brick infill cast stone parapet 7 concrete columns north facade; 6-story flour mill flat roof concrete frame red brick; engine room; concrete grain elevator taller than mill rectangular headhouse; cylindrical concrete bins 4+22, second headhouse.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `3b8f44ad-bd58-4659-96a7-f9f603a3d461` v4, score 29.1, dist 10.9 m,
area 704.2 m², sources ['Microsoft ML Buildings']. identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin field not in footprint.
Anchor = footprint ring vertex-mean (-97.08486637, 36.70288185), never the NRHP point [-97.08486999999997, 36.702630000000056].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-16.92,16.92] v[-10.41,10.41] m on footprint axes
   (u at 88.3°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 19.0 m / total 23.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin field not in footprint. NPS Text digitized (Photos placeholder; embedded aerial") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100004172 Ponca City Milling Company Elevator
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin field not in footprint. NPS Text digitized (Photos placeholder; embedded aerial
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling complex: 1-story Neo-Classical office flat roof concrete post/beam red brick infill cast stone parapet 7 concrete columns north facade; 6-story flour mill flat roof concrete frame red brick; engine room; concrete grain elevator taller than mill rectangular headhouse; cylindrical concrete bins 4+22, second head Model: 1. Massing: footprint-rooted rect u[-16.92,16.92] v[-10.41,10.41] m on footprint axes (u at 88.3°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 29.1, dist 10.9 m, area 704.2 m², sources ['Microsoft ML Buildings']. identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin fie Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex/fragment: chosen cand1 score 29.1 dist 10.9 area 704 mill/office footprint; cand0 south bins/elevator and cand2 merged rejected as fragments; silos/headhouse modelled at south end of frame, full bin field not in footprint. NPS Text digitized (Photos placeholder; embedded aerial
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded aerial/photos), Section 7 read. L-shaped Ponca City Milling complex: 1-story Neo-Classical office flat roof concrete post/beam red brick infill cast stone parapet 7 concrete columns north facade; 6-story flour mill flat roof concrete frame red brick; engine room; Stage-5 fix components: parapet, arch, reveals (evidence-supported: parapet, arch, reveals; unsupported/generic: none); triangles 1594->1642, bbox [20.9, 24.2, 34.3]->[21.5, 24.2, 34.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
