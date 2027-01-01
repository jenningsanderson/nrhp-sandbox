---
nrhp_ref: '96000979'
name: Tabor House
state: oklahoma
county: mcintosh
city: Checotah
address: 631 W. Lafayette
gers_id: 82d48ba8-12d6-4b64-9f9a-6e5717866c08
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.52802118
lat: 35.47049478
eave_height_m: 6.3
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000979
sculpt: sculpt.py
anchor:
  lon: -95.52802118
  lat: 35.47049478
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000da6c510bcae157c0e3df675c38bc414051723dc0c9e157c0c4ee963f3abc4140ec6179a1cae157c0b840dd9b3abc41404b3ca06ccae157c02f579aef3bbc4140aa865858cbe157c0a026e9503cbc4140f7c4df9bcbe157c0a1fe0ea03abc414038c8da95cce157c0230b3d073bbc4140af264f59cde157c00e7ff21c36bc414033c92313cbe157c0c776082d35bc4140d436b4b7cae157c02b92657737bc4140b61d09eacae157c0b4475e8c37bc41407b336abecae157c00dbb39a638bc4140da6c510bcae157c0e3df675c38bc4140
  bbox:
  - -95.5281585
  - 35.4703728
  - -95.5279389
  - 35.4705907
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000979 — Tabor House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

Two-story Prairie School Tabor House faces south, one-story partial wraparound porch hipped wood-shingle roof tapered columns sandstone piers, east long bay window + porte-cochere/sleeping porch above with ribbon windows and drive-through, hipped main roof flared wide boxed eaves wood shingles, asbestos shingle siding painted gray white/blue trim, 1/1 windows, south two large windows each floor + small center upper, west stepped stair windows; photos show porch, porte-cochere right, hip roof.

## Match decision

Chosen GERS `82d48ba8-12d6-4b64-9f9a-6e5717866c08` v2, score 90.0, dist 0.0 m,
area 270.3 m², sources OpenStreetMap, Microsoft ML Buildings.
point-in-footprint score 90.0 area 270.3 m2 23.0x15.8 m incl porch/porte-cochere.
Anchor = footprint ring vertex-mean (-95.52802118, 35.47049478), never the NRHP point
(-95.52808076299999, 35.47050910400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.0×15.8 m block (centre offset 1.56,-1.59 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 6.3 m / total 8.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): tapered columns/sandstone piers, porch+porte-cochere mass, ribbon windows, gray/blue palette. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 96000979 Tabor House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: wraparound porch and east porte-cochere/sleeping porch render as long thin canopies on stilts; tapered columns/sandstone piers, ribbon windows and gray asbestos siding with blue trim barely read
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story Prairie School house with hipped flared-eave roof, porch and porte-cochere massing present; point-in footprint incl porch/porte-cochere score 90. Openings sparse vs south large windows/stair windows.
Regression/detail check: Windows regular 1/1, no spurious dormers/chimney/spire; porch column silhouette weak.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: wraparound porch and east porte-cochere/sleeping porch render as long thin canopies on stilts; tapered columns/sandstone piers, ribbon windows and gray asbestos siding with blue trim barely read
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (tapered columns/sandstone piers, porch+porte-cochere mass, ribbon windows, gray/blue palette). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
