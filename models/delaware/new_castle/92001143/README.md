---
nrhp_ref: '92001143'
name: Archmere
state: delaware
county: new_castle
city: Claymont
address: 3600 Philadelphia Pike
gers_id: 4fb9dbe7-f9b4-40bb-83f5-bb98b59d304d
overture_version: 2
status: finished
lon: -75.45382459999999
lat: 39.802390224999996
eave_height_m: 10.2
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001143.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001143.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001143
anchor:
  lon: -75.45382459999999
  lat: 39.802390224999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f867ab370fdd52c02da17197b3e643405f9be84e0bdd52c049edeafaaae643408cbcac8905dd52c05e17d929b1e6434096e5907909dd52c0e2c226d7b9e64340b9cfe0a50add52c0a2630795b8e643401e673ff70add52c00c8a8b48b9e643408d2a1e720edd52c06ee6eb8db5e64340b7369e190edd52c062c8a0c9b4e64340f867ab370fdd52c02da17197b3e64340
  bbox:
  - -75.4540538
  - 39.8020929
  - -75.453463
  - 39.8025464
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001143 — Archmere

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Italian Renaissance limestone palazzo (The Patio, 1916-18): 'block of white Kentucky limestone', 'Eight symmetrically-placed limestone chimneys rise from the orange-tiled hip roof', eleven-bay west facade with seven-bay central pavilion and one-story porte cochere, seven-bay south facade, one-story arcaded porch centre of east facade, Palladian windows at ends of north/south elevations, 48-ft-square courtyard with 50-ft stained-glass skylight hidden under hip roof (not modelled externally). First-floor 12/12 sash, second 8/12. Photos: gate p.1, west facade p.3 viewed.

MATCH: REASSIGNED from top candidate d4233ea9 (score 56.9, 1000 m2, unnamed academy building) and 5fb4dac4 (54.1, 476 m2) to candidate 3 named 'The Patio' — the nomination's own name for the house ('The Patio, as the house is known'); 1390 m2 square plan + porte-cochere projection matches 11x7-bay palazzo around 48-ft courtyard. Other contributing resources (gate/fence/drive, academy halls) not modelled.

Identity confidence: confident — exact name 'The Patio' + size/plan convergence, despite lower score. Chosen GERS 4fb9dbe7-f9b4-40bb-83f5-bb98b59d304d v2,
score 38.9, dist 31.1 m, area 1389.7 m2,
Overture height 7.061427116394043, name 'The Patio', evidence ['polygon-overlap 1.00 of footprint'].
NRHP point [-75.4543940335691, 39.802264759644125] (never the anchor).
Anchor = footprint ring vertex-mean (-75.45382459999999, 39.802390224999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 10.2 m, total 14.8 m. Eave 10.2/hip ridge 14.4/chimneys 14.8 m from two tall floors + third floor hidden by roof (text) and west-facade photo proportions; Overture height 7.06 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Stage-5 fix (fixer NF37, judge NJ35 HELD 3.40)
Largest discrepancy addressed: projecting seven-bay central pavilion added to west facade (0.75 m, its seven bays moved onto the pavilion front, string courses carried over), projecting corner pavilions added at the end bays of the seven-bay south facade with Palladian windows + balustraded double windows above, and the porte-cochere rebuilt from a columned slab into a rectangular arcade block (central arch flanked by smaller arches, piers/lintel, eight composite columns, paired pilaster strips, balustrade on front and sides). Hip roof lowered 14.4→13.5 m ridge, inset 8.5→7.0, per west-facade photo. Related judge items: east facade now five French doors centre with regular windows flanking on the 11-bay rhythm (was seven doors) and five arcade arches + balustrade crown on the east porch; south facade seven bays (was eight); Palladian end windows on north/south now replace the regular end windows instead of duplicating them; corner quoins added. Render checked (cache-NC33/fix-92001143.png): east arcade/balustrade and regular bays read correctly; painter-sort occludes part of the far facade as before. `rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp clean).

## Judge reviews

# Judge NJ35 — 92001143

Final scores: 3.5/3.0/3.0/4.0/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Flat facades with no projecting central/corner pavilions and the porte-cochere reduced to a columned slab (no central arch/block), under an over-dominant hip roof.
footprintProblem: none

Massing/roof 3.5: square palazzo block, orange hip roof, porte-cochere and east porch slabs present, but roof (10.2-14.4 m, inset 8.5) dominates vs photo and pavilions do not project. Openings/bays 3.0: eleven-bay west correct, but east modelled as seven doors (text: five-bay music room/arcaded porch centre), south given eight bays vs seven, and Palladian arches duplicate regular end windows on north/south. Features 3.0: eight limestone chimneys, string-course bands, columns and balustrade present; porte-cochere arch/block, quoins, window balustrades and dentil/shield frieze absent, east arcade is a flat slab not arched. Materials/color 4.0: sculpt.py WALL pale limestone [0.87,0.84,0.76] ashlar and ROOF orange tile [0.72,0.38,0.22] match text (scored from palette, not beige render). Footprint fit 3.5: reassigned 'The Patio' footprint, square plan/area converge, but porte/east-porch projections extend beyond the single footprint notch. Identity confidence: confident - exact nomination other-name 'The Patio' plus size/plan; academy halls/gate correctly not modelled. Renderer painter-sort occludes some openings; counts checked in sculpt.py.
Identity: confident

## Re-judge NR29 (independent, stage-5)
Re-judge scores: 3.5/3.5/3.5/4.0/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Palladian end windows are single arched lights (not tripartite) and the dentil/rosette/shield frieze and below-window balustrades are still absent.
footprintProblem: none

Candidate verified byte-identical to rounds/stage-5.gltf (cmp clean) and rendered fresh; compared with nomination Section 7 and Photos pp.3 (west) and 5 (east arcade) in cache-NC33. Massing/roof 3.5: stage-5 fixes the prior largest discrepancy — projecting seven-bay west central pavilion, projecting south corner pavilions, porte-cochere rebuilt as a rectangular arcade block with central + smaller side arches, and hip ridge lowered to 13.5 m; square palazzo block and eight chimneys read correctly, though pavilion projection is shallow and the hip still reads broad. Openings/bays 3.5: west eleven bays with centre seven on the pavilion, east five French doors centre with regular flanking windows, south seven bays and north eight bays with Palladian ends replacing (not duplicating) regular end windows — all prior count errors fixed, regular rhythm, no regression; Palladian form itself is simplified. Features 3.5: eight porte columns, paired pilasters, porte/east-arcade/Palladian balustrades, five east arcade arches, string courses and corner quoins now present; frieze ornament and window balustrades/hoods missing. Materials/color 4.0: scored from sculpt.py palette, not the beige flat render — WALL pale limestone [0.87,0.84,0.76] ashlar texture and ROOF orange tile [0.72,0.38,0.22] match white Kentucky limestone / orange-tiled hip roof in text. Footprint fit 3.5: 'The Patio' square footprint filled; pavilion/porte/east-porch projections extend modestly beyond the single footprint notch, as before. Identity confidence: confident — exact nomination other-name 'The Patio' plus square plan/size convergence; gate/academy halls correctly not modelled.
Identity: confident
