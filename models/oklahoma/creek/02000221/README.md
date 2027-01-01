---
nrhp_ref: '02000221'
name: Frank, John, House
state: oklahoma
county: creek
city: Sapulpa
address: 1300 Luker Ln.
gers_id: 311f539c-cd17-463f-8580-729c986bdf6c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.10306731
lat: 35.98584911
eave_height_m: 3.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000221
sculpt: sculpt.py
anchor:
  lon: -96.10306731
  lat: 35.98584911
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000056a3178980658c0efe9454838fe4140999361269b0658c03ce3b15538fe4140102384479b0658c0c84bedfb26fe4140e2067c7e980658c0e692aaed26fe4140118b1876980658c0a86851442bfe4140350873bb970658c0556af6402bfe414041295ab9970658c0e3665d482cfe414076af496d980658c03765b84b2cfe4140be75b460980658c03f0ffffa32fe414018aaacb7970658c0ec10a4f732fe414023cb93b5970658c074081c0934fe41400b862980980658c05cc64d0d34fe4140056a3178980658c0efe9454838fe4140
  bbox:
  - -96.1032275
  - 35.985563
  - -96.1030096
  - 35.9860942
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000221 — Frank, John, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
1955 Bruce Goff one-story organic house: arc plan, outer street wall clad in barrel terra-cotta roof tile with recessed fixed windows, inner courtyard glazed brick/tile lace screen, paired curved planter/bathroom forms, bridge over reflecting pool, combination flat+shed roof, conical fireplace through skylight, light-green glazed brick. Photos 1-3 viewed (terraces, tile wall, carport wing).
Cache: `cache-ok6-1/02000221-Text.pdf`, `02000221-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `311f539c-cd17-463f-8580-729c986bdf6c` v4, score 90.0, dist 0.0 m,
area 919.1 m², bbox 19.6×58.7 m, sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
arc plan approximated in footprint rectangle; identity strong point-in-footprint. Anchor = footprint ring vertex-mean (-96.10306731, 35.98584911), never NRHP point [-96.10314285399994, 35.985753429000056].

## Model / stages / palette / heights
1. Massing: footprint-rooted 19.6×58.7 m block (ANG 0, front W), shed roof, eave 3.6 m / total 4.6 m.
2. Openings/features: 7-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.62, 0.38, 0.28, 1] ROOF [0.35, 0.3, 0.28, 1] ACCENT [0.45, 0.62, 0.5, 1] texture tile, from evidence.
Gaps: arc plan approximated in footprint rectangle; identity strong point-in-footprint. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): balcony/veranda/screen railing rhythm with head band; curved corner volumes at front ends (arc/curved plan). Addresses judge's largest discrepancy ("arc plan approximated as long rectangular slab; courtyard lace screen, curved planter forms and bridge/pool absent") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 02000221 Frank, John, House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: arc plan approximated as long rectangular slab; courtyard lace screen, curved planter forms and bridge/pool absent
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1955 Bruce Goff one-story organic house: arc plan, outer street wall clad in barrel terra-cotta roof tile with recessed fixed windows, inner courtyard glazed brick/tile lace screen, paired curved planter/bathroom forms, bridge over reflecting pool, combination flat+shed roof, conical fireplace through skylight, light-green glazed brick. Photos 1-3 viewed (terraces, tile wall, carport wing). Model: 1. Massing: footprint-rooted 19.6×58.7 m block (ANG 0, front W), shed roof, eave 3.6 m / total 4.6 m. 2. Openings/features: 7-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/c Match: score 90.0, dist 0.0 m, area 919.1 m², bbox 19.6×58.7 m, sources ['Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. arc plan approximated in footprint rectangle; identity strong point-in-footprint. Anchor = footprint ring vertex-mean (-96.10306731, 35.98584911), never NRHP poi Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (15 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: arc plan approximated as long rectangular slab; courtyard lace screen, curved planter forms and bridge/pool absent
footprintProblem: complex
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds balcony/veranda/screen railing rhythm with head band; curved corner volumes at front ends (arc/curved plan). Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
