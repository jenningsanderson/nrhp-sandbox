---
nrhp_ref: '82002098'
name: Longino, Dr. H. A., House
state: arkansas
county: columbia
city: Magnolia
address: 317 W. Main St.
gers_id: 7b5a1a42-0cb4-4718-8abb-4e87aacd16bd
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity held: see README match decision'
lon: -93.24327698
lat: 33.26689549
eave_height_m: 7.0
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002098
sculpt: sculpt.py
anchor:
  lon: -93.24327698
  lat: 33.26689549
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000020759bb924f57c0fc389a232ba240409d9a7054934f57c025b847252ba24040e477e459934f57c0ecc5ab0727a24040bb438a01924f57c004087a0327a2404086a3f501924f57c0bd89c67f26a24040aac42bff904f57c0d4cb947b26a240408c6665fb904f57c056140a6c29a24040167ebacb8f4f57c06e56d86729a240408ddfcac88f4f57c01333b1af2ba240402ce5c63e924f57c0e4ae14b82ba2404062855b3e924f57c0370994032ca24040a3e716ba924f57c0618841052ca24040020759bb924f57c0fc389a232ba24040
  bbox:
  - -93.2433686
  - 33.2667994
  - -93.2431509
  - 33.2669684
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity held: see README match decision'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002098 — Longino, Dr. H. A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; embedded nomination photos viewed where present)

1910 Dr H. A. Longino House: two-storey three-bay salmon brick veneer, low-pitched hipped terra-cotta tile roof with central dormer and cresting, broad entablature wrapping house/porch/porte-cochere, large front porch on brick piers terminating in NE porte-cochere, French doors with small-paned sidelights/transoms opening to porch-roof balustrade, 12/1 double-hung windows symmetrically arranged, narrow brick quoins, three chimneys, west dining alcove projection, rear south porch. Section 7 read; embedded photos mostly interior/carriage house. Photos PDF in cache is an invalid placeholder for this tranche;
evidence is the Text PDF (Section 7 + embedded photo pages). Mapillary not used.

## Match decision

Nearest candidate 11.5m, score 28.5, area 270.2m2, complex 20.2x18.8m outline fits house+porch/porte-cochere; smaller/west neighbours rejected. Assumptive nearest <=25m on W. Main; identity_held.
Chosen GERS `7b5a1a42-0cb4-4718-8abb-4e87aacd16bd` v4, area 270.2 m².
Anchor = footprint ring vertex-mean (-93.24327698, 33.26689549), never the NRHP point
(-93.24346755899995, 33.266753117000064). Frame u at 0°, 20.3×18.7 m footprint bbox
(centre offset u1.6/v-1.28 m from anchor, folded into frame transform).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors/windows, porch/portico/dormers as documented.
3. Refinement: bands/cornices, chimneys, columns, steps, signage band
   (lettering not modelled) as documented.

Heights eave 7.0 m / total 9.3 m from storey count and photo
proportion. Palette wall [0.72, 0.45, 0.36, 1] roof [0.6, 0.34, 0.24, 1] accent [0.18, 0.22, 0.26, 1],
texture brick. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge — 82002098 Longino, Dr. H. A., House

Independent judge (separate from sculptor), 2026-12-31. Evidence: nomination Section 7 + embedded/B&W photo pages from sculptor cache (Photos PDF placeholder where noted in README); candidate.gltf rendered with pipeline/render_gltf_png.py and compared with sculpt.py/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: front three-bay openings/doors float on the bbox north plane in front of the porch and facade wall
footprintProblem: complex

Identity: identity_held: assumptive nearest 11.5 m on W. Main, 7b5a1a42-0cb4-4718-8abb-4e87aacd16bd.

Critique: Salmon brick, low hipped terracotta roof, central dormer, broad porch on brick piers terminating in porte-cochere, porch-roof balustrade, entablature band and three chimneys are strong identity features. West alcove/rear porch are only implied by the complex outline. Regression/detail: window rhythm regular, dormer/chimney counts documented, no cresting detail but no spurious ornament.
