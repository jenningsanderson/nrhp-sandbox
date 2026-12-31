---
nrhp_ref: '86001151'
name: Kayser, George R., House
state: arizona
county: mohave
city: Kingman
address: 604 E. Oak St.
gers_id: 863a4ab7-f90b-4d0b-85c4-351fb65e4f44
overture_version: 2
status: finished
held_reason: null
lon: -114.0488934
lat: 35.18983684
eave_height_m: 6.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001151
sculpt: sculpt.py
anchor:
  lon: -114.0488934
  lat: 35.18983684
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000084b1cfad21835cc066b6d03a4f9841406bb180ae22835cc02e2691d8499841402bb4bd2720835cc0828648974898414043b40c271f835cc02657b1f84d98414084b1cfad21835cc066b6d03a4f984140
  bbox:
  - -114.0489918
  - 35.1897153
  - -114.0487764
  - 35.1899179
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 86001151 — Kayser, George R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

c.1911 George R. Kayser House, Neo-Colonial Revival, 2 stories 60ft wide, wood clapboard, shingles on dormers, hip shingle roof boxed eaves, leaded-glass front windows, 1/1 paired/discrete, central original door, complete wraparound verandah on wood columns, lattice below porches, dormers on each roof slope with gablets front/rear, concrete chimney (inventory pp.1-2, photo S). Text not digitized.

## Match decision

Chosen GERS `863a4ab7-f90b-4d0b-85c4-351fb65e4f44` v2, score 51.1, dist 5.5 m,
area 278.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score51.1 d5.5m area278.3 named George R. Kayser House, margin16.4.
Anchor = footprint ring vertex-mean (-114.04889340, 35.18983684), never the NRHP point
(-114.04876312299996, 35.18974438500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×14.7 m block on footprint axes (u at 73.0°,
   front at +v), hip roof, 2 floor(s), eave 6.4 m / total 9.0 m.
2. Openings/features: front bays [0.16, 0.34, 0.66, 0.84], door at t=0.5, 3
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (wrap), documented features in sculpt.py Stage 3,
   foundation band; wall texture clapboard, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): verandah completed on both sides with square columns and lattice skirt; leaded-glass front windows enlarged. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001151 Kayser, George R., House

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001151-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Complete wraparound verandah reduced to small side porches; leaded-glass front windows not distinguished
footprintProblem: none

## Critique
2-story Neo-Colonial, 60x45ft, hip shingle roof, dormers each slope, wraparound verandah on columns, lattice below. Render hip+dormers+clapboard palette credible, openings regular, but verandah does not wrap and dormer gablets crude.

## Regression / detail check
Windows regular; dormers present but chunky; verandah silhouette incomplete.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001151-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Side openings sparse and dormer gablets chunky; leaded-glass front windows not distinguished
footprintProblem: none

### Critique
Hip roof with dormers on slopes, 2-story clapboard massing and named footprint (278.3m2, margin 16.4) fit 60ft-wide plan; verandah now completed on both sides with square columns and lattice skirt, enlarged front windows. Materials credible if plain.

### Regression / detail check
Verandah completion is evidence-based, no regression; windows regular, dormers present on each slope, verandah silhouette now wraps.
