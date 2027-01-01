---
nrhp_ref: '10000623'
name: Nickel Ensor McClure House
state: oklahoma
county: woods
city: Alva
address: 1301 Locust
gers_id: f56c2d2d-3e88-4f72-9e80-3f999af2341e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.67841593
lat: 36.80213733
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000623
sculpt: sculpt.py
anchor:
  lon: -98.67841593
  lat: 36.80213733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008de7d8e66bab58c0ccdf7316ac664240b16197f26bab58c086f766e5a8664240a0fcdd3b6aab58c07abf76d5a8664240f9ff27356aab58c0559ba49eaa66424082fdd7b969ab58c0d81d9c99aa664240dce918a169ab58c016516e36b166424057e883656cab58c01c846f50b1664240040132746cab58c048fb1f60ad664240347161936bab58c0787fbc57ad664240e78efe976bab58c00da1ef13ac6642408de7d8e66bab58c0ccdf7316ac664240
  bbox:
  - -98.6784945
  - 36.8020274
  - -98.6783221
  - 36.8022862
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000623 — Nickel Ensor McClure House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): open wrap portico with central arch + leaded triple window, French doors, balcony/balconette doors, regular 12/1-6/1 windows all elevations, east/west cross gables, dark glass accent (was pale); addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/3/3 = 2.6, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF not digitized, Text-embedded photos viewed (east/north/west elevations, garage). 1909 three-storey+basement Romanesque Revival buff-brick George Barber kit house, clay-tile hipped roof with cross gables/gabled dormers and cast-stone cresting, cast-stone belt/rusticated base, east primary facade with central brick arch on squat Doric columns, wrap-around portico east+north with half-hip tile roof, brick floral balustrade, conical turret at NE end of portico, leaded-glass triple window behind arch, French doors both ends, 2nd-floor central balcony, 3rd-floor balconette under central dormer, 12/1 and 6/1 wood windows cast-stone sills/lintels, north porte-cochere/entry, slope brick chimneys. Contributing garage not modelled (matched building only).

## Match decision

Chosen GERS `f56c2d2d-3e88-4f72-9e80-3f999af2341e` v4, score 38.6, dist 1.4 m,
area 357.0 m², sources Microsoft ML Buildings. score 38.6 dist 1.4m area 357m2 margin 11.0; outline 15x29m incl wrap porch fits house+portico, point just west of footprint.
Anchor = footprint ring vertex-mean (-98.67841593, 36.80213733), never the NRHP point
(-98.67850980199995, 36.80218766200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -6.0..6.0 m, v -11.0..15.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 9.6 m / total 13.2 m from nomination form and photo
proportion. Palette WALL [0.72, 0.58, 0.42, 1] / ROOF [0.55, 0.3, 0.2, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 10000623 Nickel Ensor McClure House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/3/3 = 2.6
Verdict: HELD
Largest discrepancy: wrap-around portico with conical turret, central arch/balcony/balconette, cross gables/gabled dormers and leaded triple window barely read; walls largely blank
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Three-storey buff-brick house with clay-tile hipped roof, chimneys and porch mass present; footprint incl wrap porch score 38.6. Romanesque Revival detail lost, garage unmodelled.
Regression/detail check: Windows sparse regular, chimneys present, dormers/turret silhouette missing, no spurious spire.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3/3 = 3.00
Verdict: HELD
Largest discrepancy: stage-5 fix improves but does not fully resolve: wrap-around portico with conical turret, central arch/balcony/balconette, cross gables/gabled dormers and leaded triple window barely read; walls largely blank
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): open wrap portico with central arch + leaded triple window, French doors, balcony/balconette doors, regular 12/1-6/1 windows all elevations, east/west cross gables, dark glass acc…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
