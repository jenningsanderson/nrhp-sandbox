---
nrhp_ref: '83001389'
name: Chambers House
state: delaware
county: new_castle
city: Newark
address: S. College Ave.
gers_id: 965ad363-eb23-4e13-91f6-91f04ffd0e32
overture_version: 2
status: held
lon: -75.7539114
lat: 39.67827082
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001389.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001389.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001389
anchor:
  lon: -75.7539114
  lat: 39.67827082
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000076bba8273df052c0f5f75278d0d643401cb85e2e3df052c017dc6a31d3d64340746a1d0b40f052c00ba47a21d3d64340aa0ab20a40f052c023e6481dd3d643402c56c33442f052c06aacb310d3d6434085590d2e42f052c08456163bd0d64340f19f6ea040f052c0e9915044d0d643401a1f1ca240f052c000ba79f4d0d6434015be086440f052c0957950f5d0d64340b59ec66240f052c02a81de65d0d6434076bba8273df052c0f5f75278d0d64340
  bbox:
  - -75.7540409
  - 39.6782297
  - -75.7537326
  - 39.6783201
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001389 — Chambers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text p.42: 'Queen-Anne style, two-story, frame dwelling...1890...rectangular with a gable end facade...cross gables, bay windows, a wrap-around porch'; weatherboard, 2/2 sash, paneled shutters first/louvered second; facade gable 3 bays first, transomed doorway in glazed 3-sided vestibule, 2nd-floor bay window fish-scale/diamond shingles; porch to south elevation, paired Tuscan columns on tall brick piers, turned baluster railing, notched rafter ends; facade+cross gables chamfered diagonal bracing, hexagonal shingles; standing seam tin roof; carriage house rear (2nd contributing, separate - not in footprint). Photo NE facade: gable front east, wrap porch, cross gable north, bay window.

Match decision: Top candidate: score 90.0, point-in-footprint, dist 0.0 m, area 244.6 m2, Overture name 'University Visitors Center Annex' (current use). Rectangle 26.4x9.9 m is longer than 1890 house alone - western part modelled as lower rear annex wing, flagged; carriage house excluded.
Identity confidence: confident - point-in-footprint + address/use; footprint includes rear annex extension. Chosen GERS 965ad363-eb23-4e13-91f6-91f04ffd0e32 v2,
score 90.0, dist 0.0 m, area 244.6 m2,
Overture height 6.485074520111084, name 'University Visitors Center Annex', evidence ['point-in-footprint', 'dist 0.0m'].
NRHP point [-75.75380441999994, 39.67827595700004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7539114, 39.67827082), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form: 2-story frame Queen Anne, east gable facade, cross gables N/S, wrap porch east+south on brick piers, 2nd-floor facade bay, tin roof; lower west rear annex in footprint.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   porches/chimneys/dormers as documented.

Heights: eave 6.8 m, total 10.4 m. Two-story Queen Anne: eave 6.8 m, gable ridge 10.4 m; Overture height 6.49 m near eave. Text address 196 S. College Ave.
Uncertainties: West annex date/form undocumented in nomination; shingle patterns/bracing approximated; carriage house not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Stage-5 fix (judge NJ22, HELD 3.2)
West annex shrunk from a 10 m footprint-length block (eave 5.4/ridge
8.0) to a short, low, set-in rear ell (4.5 m, eave 4.6/ridge 6.4,
narrower than the main block), so the 1890 Queen Anne gable-front block
dominates; the rest of the too-big footprint is left unfilled. Tall
porch piers now use a brick-brown accent palette instead of the
weatherboard wall material. Undocumented chimney removed (none in the
NE photo roofline). Regression check: gable facade, cross gable, wrap
porch, paired columns and regular sash unchanged; annex windows
regular. candidate.gltf = rounds/stage-5.gltf (cmp clean), render
checked against the NE-facade photo.

## Judge reviews

# Judge NJ22 — 83001389 Chambers House

Final scores: 3.0/3.5/3.5/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Footprint-length west annex makes the house far longer than the 1890 Queen Anne block in the NE photo, diluting its gable-front identity.
footprintProblem: too-big

Justification: Massing/roof 3.0: east gable-front 2-story block, cross gable and wrap porch are recognisable, but lower west annex extends total length to c.26 m. Openings/bays 3.5: 3-bay facade, gable window, south/north regular sash and facade bay window match text/photo; glazed vestibule simplified to flat door. Features 3.5: paired Tuscan columns on tall piers, rail, cross gable and 2nd-floor bay present; fish-scale/hexagonal shingles, diagonal bracing, shutters and notched rafters absent. Materials/color 3.5: WALL weatherboard palette [0.88,0.85,0.78], texture averages (223,216,198), tin roof baseColorFactor [0.42,0.44,0.46]; brick piers wrongly use wall material (wall has baseColorTexture, no baseColorFactor). Footprint fit 2.5: point-in-footprint but 244.6 m2 rectangle includes undocumented rear annex beyond historic house; carriage house correctly excluded.

Identity: Confident identity (point-in-footprint, S. College Ave. use/name) but footprint includes annex extension, so building extent is too big.

## Re-judge NR17 (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Too-big footprint remainder is left unfilled with only an inferred short rear ell, and fish-scale/hexagonal shingles, diagonal bracing and shutters remain absent.
footprintProblem: too-big
Justification: Candidate (=rounds/stage-5.gltf, cmp clean) rendered to judge-scratch-NR17 and compared with cache-NC22 NE-facade photo + prior JUDGE.md. Stage-5 fix verified: west annex shrunk to a short low set-in ell so the Queen Anne gable-front block, cross gable, wrap porch and facade bay dominate; brick-brown porch piers and chimney removal correct; regular sash unchanged (no regression). Materials palette: weatherboard texture, WALL [0.88,0.85,0.78], tin roof [0.42,0.44,0.46], trim [0.88,0.83,0.72], accent [0.38,0.24,0.20] brick piers (wall baseColorFactor null, textured). Footprint fit docked for unfilled too-big extent. Identity: confident, footprint extent too big, as prior judge.
