---
nrhp_ref: '15000327'
name: Hayes-Kennedy-Rivoli Theater Building
state: oklahoma
county: kay
city: Blackwell
address: 122-124 S. Main
gers_id: 7a0e9eff-1e6f-462b-bfdb-a61c48ebf94e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.2825362
lat: 36.8034738
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000327.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000327.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000327
sculpt: sculpt.py
anchor:
  lon: -97.2825362
  lat: 36.8034738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ff5e0a0f1a5258c06c4bd356db6642407cdc12141a5258c099fc0571d46642403f9b0b12115258c0f9043f60d4664240eb9cb00e115258c097bc4bf3d86642407f390e17145258c0a9f92af9d866424055ba6015145258c0dd90eb4bdb664240ff5e0a0f1a5258c06c4bd356db664240
  bbox:
  - -97.2828417
  - 36.8033562
  - -97.2822911
  - 36.8035687
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000327 — Hayes-Kennedy-Rivoli Theater Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Art Deco Hayes-Kennedy-Rivoli Theater rectangular brick narrow west facade S Main long south elevation E Bridge flat roof full parapet castellated west/south buff brick upper facade/south white glazed terra cotta overheight first floor wrapping south bay red brick east/north tall buff penthouse NW full-width metal awning vertical sign form (lettering not modelled).
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `7a0e9eff-1e6f-462b-bfdb-a61c48ebf94e` v4, score 90.0, dist 0.0 m,
area 1011.1 m², sources ['Microsoft ML Buildings']. score 90 point-in area 1011; confident.
Anchor = footprint ring vertex-mean (-97.28253620, 36.80347380), never the NRHP point [-97.28266699999995, 36.803409000000045].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-27.17,21.84] v[-12.9,10.37] m on footprint axes
   (u at -0.3°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11.5 m / total 13.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented canopy/awning slab on brackets over entry with sign/frieze band; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 15000327 Hayes-Kennedy-Rivoli Theater Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Art Deco Hayes-Kennedy-Rivoli Theater rectangular brick narrow west facade S Main long south elevation E Bridge flat roof full parapet castellated west/south buff brick upper facade/south white glazed terra cotta overheight first floor wrapping south bay red brick east/north tall buff penthouse NW full-width metal awning vertical sign form (let Model: 1. Massing: footprint-rooted rect u[-27.17,21.84] v[-12.9,10.37] m on footprint axes (u at -0.3°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1011.1 m², sources ['Microsoft ML Buildings']. score 90 point-in area 1011; confident. Anchor = footprint ring vertex-mean (-97.28253620, 36.80347380), never the NRHP point [-97.28266699999995, 36.803409000000045]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text digitized (Photos placeholder; embedded photos), Section 7 read. Art Deco Hayes-Kennedy-Rivoli Theater rectangular brick narrow west facade S Main long south elevation E Bridge flat roof full parapet castellated west/south buff brick upper facade/south white glazed terra cotta overheight first floor wrapping Stage-5 fix components: canopy, parapet, arches, pilaster (evidence-supported: canopy, parapet, arches; unsupported/generic: pilaster); triangles 624->1082, bbox [51.3, 15.0, 24.2]->[51.3, 15.0, 25.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
