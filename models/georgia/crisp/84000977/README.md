---
nrhp_ref: '84000977'
name: US Post Office--Cordele
state: georgia
county: crisp
city: Cordele
address: 102-104 6th St.
gers_id: d9583590-37c9-49fa-98bf-1d97be3b1958
overture_version: 2
status: finished
held_reason: null
lon: -83.78144925
lat: 31.96882325
eave_height_m: 8.5
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000977.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000977.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000977
sculpt: sculpt.py
anchor:
  lon: -83.78144925
  lat: 31.96882325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d93f4f0306f254c0fcaa5ca8fcf73f403541d47d00f254c03d9aeac9fcf73f4006bd378600f254c0ac8e1ce90cf83f40c1fd800706f254c00b9755d80cf83f40d93f4f0306f254c0fcaa5ca8fcf73f40
  bbox:
  - -83.781618
  - 31.968699
  - -83.78128
  - 31.968947
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000977 — US Post Office--Cordele

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: HELD by independent judge (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence

US Post Office, Cordele (1912/13): two-story limestone Beaux-Arts, symmetrical facades, coupled Ionic pilasters on Eleventh Street facade, stone dentil cornice/plain frieze/decorative stone parapet, main-story Palladian-arch windows (1/1 double-hung with radial fanlight), second-story wood casements, metal front roof not visible from street, 1966 white-brick rear addition. Photo 1 (view from 6th Street, 7 bays) viewed.
NPS PDFs fetched cache-first into tranche cache-ga9 (sequential, paced; no 429).
Mapillary not used — NPS text/photos sufficient except where photos not digitized (flagged above).

## Match decision

Chosen GERS `d9583590-37c9-49fa-98bf-1d97be3b1958` v2, score 90.0, dist 0.0 m,
area 865.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 90.0 point-in-footprint, dist 0.0m, area 865.9m2 vs documented first floor 8,511sf=791m2; margin 62.3. Identity confident.
Anchor = footprint ring vertex-mean (-83.78144925, 31.96882325), never the NRHP point
(-83.78152029499995, 31.968882748000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.8×27.3 m frame (u at 180.4°, front at +v),
   roof/porch/addition massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: columns/rails/bands/chimneys/steps and documented features; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): rebuilt coupled Ionic pilasters as true pairs (fixing box-argument order), added dentil brackets, solid decorative parapet+rail, enlarged Palladian-arch windows, calmed/inset roof slabs, deepened limestone, reduced rear addition; footprint unchanged.
   Regression check vs stage-3: no unevidenced complexity added; openings remain regular.

Heights eave 8.5 m / total 9.7 m from story count and photo proportion
(see sculpt.py SPEC note). Palette/texture `ashlar` from documented materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow the
documented rhythm. Simplified details are noted inline in sculpt.py comments.

## Judge reviews

# Judge review — 84000977 (independent judge j-ga9, separate from sculptor)

Scores: 3/3.5/3/3.5/4 = 3.4
Verdict: HELD
Largest discrepancy: Beaux-Arts facade detail is simplified to thin pilaster strips and a rail; dentil cornice, decorative parapet, Palladian-arch main windows and coupled Ionic pilasters need more relief, and the roof slab reads chaotic
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Stage-3 candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7 and cache-ga9 photos where digitized. Sculpt.py not edited.

Section 7 + Photo 1 (6th Street, 7 bays) viewed. Symmetrical limestone massing, arched main-story windows, upper casements, steps, cornice band, parapet rail and rear addition are present; identity confident (score 90, point-in-footprint, 865.9 m2 vs 791 m2 documented first floor). Below pass on feature relief/roof treatment, not footprint. Regression/detail: bay rhythm regular; no chimneys/dormers, lettering not modelled.

## Re-judge — rj-ga9 (independent, separate from sculptor/fixer)

Final scores: 3.5/3.5/3.5/3.5/4 = 3.6
Verdict: PASS
Largest discrepancy: Beaux-Arts relief still simplified (pilasters/dentils/parapet thin at map scale) and lettering not modelled
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified identical to rounds/stage-5.gltf (md5) and rendered with pipeline/render_gltf_png.py; compared with stage-3 render, nomination Section 7 and cache-ga9 photos (80001018 text-only, photos not digitized). Sculpt.py not edited.

Stage-5 fix verified vs stage-3: coupled Ionic pilasters rebuilt as true pairs, dentil brackets, solid decorative parapet+rail, enlarged Palladian-arch main windows, roof slabs calmed/inset, rear addition reduced. Symmetrical limestone massing and 7-bay rhythm match Photo 1/Section 7. Regression/detail: bays regular, no chimneys/dormers; identity confident (score 90, point-in-footprint).
