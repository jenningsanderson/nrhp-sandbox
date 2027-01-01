---
nrhp_ref: '84003443'
name: Public Service of Oklahoma Building
state: oklahoma
county: tulsa
city: Tulsa
address: 600 S. Main St.
gers_id: d57a45b2-52df-465c-ad27-a7e3c16d3058
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.9897782
lat: 36.1502475
eave_height_m: 24
total_height_m: 27
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003443
sculpt: sculpt.py
anchor:
  lon: -95.9897782
  lat: 36.1502475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000000ac9b89855ff57c02ead86c43d134240044e000f56ff57c0a44d7a843f1342402d54484357ff57c08df73eb03e1342409654b7c45bff57c0f943d8953b134240dcfde0325dff57c0fa0159993a134240e3daf5775bff57c0c806770c341342400a2b155454ff57c0dd92c1f6381342400ac9b89855ff57c02ead86c43d134240
  bbox:
  - -95.9900634
  - 36.1500259
  - -95.989522
  - 36.1503759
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

# 84003443 — Public Service of Oklahoma Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Public Service of Oklahoma Building 1929, five stories+basement (framed for more), light stone Art Deco, stepped/setback massing, arched ground-floor openings, regular paired windows, carved frieze at top; photo facing south.

## Match decision

Chosen GERS `d57a45b2-52df-465c-ad27-a7e3c16d3058` v4, score 90.0, dist 0.0 m,
area 1023.4 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1023 Overture name Transok Building = reuse.
Anchor = footprint ring vertex-mean (-95.98977820, 36.15024750), never the NRHP point [-95.98967731799996, 36.15021739000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-24.54,18.12] v[-16.27,7.79] m on footprint axes
   (u at 22.9°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 24 m / total 27 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003443 Public Service of Oklahoma Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Public Service of Oklahoma Building 1929, five stories+basement (framed for more), light stone Art Deco, stepped/setback massing, arched ground-floor openings, regular paired windows, carved frieze at top; photo facing south. Model: 1. Massing: footprint-rooted rect u[-24.54,18.12] v[-16.27,7.79] m on footprint axes (u at 22.9°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 1023.4 m², sources ['OpenStreetMap']. score 90 point-in-footprint area 1023 Overture name Transok Building = reuse. Anchor = footprint ring vertex-mean (-95.98977820, 36.15024750), never the NRHP point [-95.98967731799996, 36.15021739000008]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Public Service of Oklahoma Building 1929, five stories+basement (framed for more), light stone Art Deco, stepped/setback massing, arched ground-floor openings, regular paired windows, carved frieze at top; photo facing Stage-5 fix components: arches, pilaster, transom_sill, parapet (evidence-supported: arches; unsupported/generic: pilaster, transom_sill, parapet); triangles 1104->1192, bbox [48.8, 24.5, 39.0]->[48.8, 24.5, 39.0] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
