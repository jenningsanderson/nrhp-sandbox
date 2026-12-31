---
nrhp_ref: '98000733'
name: Checotah City Hall
state: oklahoma
county: mcintosh
city: Checotah
address: 201 N. Broadway
gers_id: e0201e38-73d4-42b4-8546-bf5466252bbc
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.52244427
lat: 35.47113923
eave_height_m: 7.3
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000733
sculpt: sculpt.py
anchor:
  lon: -95.52244427
  lat: 35.47113923
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000097316516ee157c0c2830b1e4bbc4140cefe40b96de157c0d8158e7b4ebc41408baabaa26fe157c0fba3b95f4fbc4140fcefd2976fe157c00105cd9d4fbc4140195f6a3a71e157c07863416150bc4140e48d27dd71e157c05c70abc54cbc4140097316516ee157c0c2830b1e4bbc4140
  bbox:
  - -95.5225747
  - 35.4710424
  - -95.522322
  - 35.471203
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000733 — Checotah City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1916 two-story flat-roof red-brick Commercial Style Checotah City Hall, west facade 43 ft symmetrical, south elevation 68 ft, brown vitrified brick decorative vertical bay divisions/corner piers/parapet panels, concrete sills, CITY HALL stone nameplate, paired sash windows continuous lintels, two west entries, south four bays with former fire-truck opening, stone-capped parapet piers; 1960s one-story garage east not modelled; photos show corner brick block + lower garage.

## Match decision

Chosen GERS `e0201e38-73d4-42b4-8546-bf5466252bbc` v1, score 90.0, dist 0.0 m,
area 249.1 m², sources OpenStreetMap.
point-in-footprint score 90.0 area 249.1 m2 12.7x20.5 m = nomination 43x68 ft; frame swapped front west short end.
Anchor = footprint ring vertex-mean (-95.52244427, 35.47113923), never the NRHP point
(-95.52247884699995, 35.471077009000055).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.7×20.5 m block (centre offset 1.83,0.26 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.3 m / total 8.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): flat parapet panels, CITY HALL nameplate, brown-brick piers/bay divisions, deeper brick. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 98000733 Checotah City Hall
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/3/2/2/4 = 2.6
Verdict: HELD
Largest discrepancy: flat roof renders as dark pyramid; CITY HALL nameplate, brown vitrified brick bay divisions/corner piers/parapet panels absent, red brick pale
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story commercial block footprint exactly 43x68ft point-in, paired sash and entries/fire-truck opening coded, but facade hierarchy lost under roof mass. East garage unmodelled.
Regression/detail check: Paired windows regular, no spurious dormers/chimney; parapet/nameplate detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/4 = 3.10
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: flat roof renders as dark pyramid; CITY HALL nameplate, brown vitrified brick bay divisions/corner piers/parapet panels absent, red brick pale
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (flat parapet panels, CITY HALL nameplate, brown-brick piers/bay divisions, deeper brick). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
