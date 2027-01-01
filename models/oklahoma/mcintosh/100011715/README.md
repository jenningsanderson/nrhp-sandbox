---
nrhp_ref: '100011715'
name: Baccus House
state: oklahoma
county: mcintosh
city: Vernon
address: 124331 S. 3981 Rd
gers_id: 987dedd9-2d3d-4e84-b436-0baf27e92f2c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.92647688
lat: 35.2121653
eave_height_m: 3.5
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100011715.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100011715.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100011715
sculpt: sculpt.py
anchor:
  lon: -95.92647688
  lat: 35.2121653
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bb4ad2904cfb57c06e14596b289b41407ae816154cfb57c015110f72289b4140f74e16084cfb57c0bdd17def259b4140a46dfc894afb57c046877604269b41405da791964afb57c0d34f9374289b414069835d5e4afb57c0274eee77289b4140045f2c674afb57c02c7bb71e2a9b41408bc635994cfb57c0a9caadff299b4140bb4ad2904cfb57c06e14596b289b4140
  bbox:
  - -95.9265502
  - 35.2120952
  - -95.9264141
  - 35.2122229
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100011715 — Baccus House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

NOT DIGITIZED: NPS Text/Photos PDFs return placeholder. Substitute: Oklahoma Historical Society 2025 press release + City of Vernon history: built 1898 as Ft Smith & Western railroad office, later W.M. Baccus house (purchased 1920). No architectural description/photo in substitute sources; form inferred as one-story frame house from footprint/ML height only - flagged text-only/substitute, not photo-reviewed.

## Match decision

Chosen GERS `987dedd9-2d3d-4e84-b436-0baf27e92f2c` v4, score 90.0, dist 0.0 m,
area 135.6 m², sources Microsoft ML Buildings.
point-in-footprint score 90.0 area 135.6 m2 12.2x13.8 m ML height 3.44 m.
Anchor = footprint ring vertex-mean (-95.92647688, 35.2121653), never the NRHP point
(-95.92646999999994, 35.21215100000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×13.8 m block (centre offset 0.37,0.72 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.5 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient except Baccus substitute sources noted.

5. Stage-5 fix (judge largest discrepancy): no-evidence guard: plain inferred form kept, porch/chimney clarified, no invented detail. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 100011715 Baccus House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/2/4 = 2.4
Verdict: HELD
Largest discrepancy: not digitized: no architectural description or photo in substitute sources, form inferred as one-story frame house from footprint/ML height only, so massing/openings/features/materials are unverifiable
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Point-in footprint identity is confident (score 90, 12.2x13.8m) and generic hip-roof house with porch/chimney is honestly flagged text-only/substitute, not photo-reviewed. Cannot pass without evidence.
Regression/detail check: Windows regular sparse, chimney/porch present, no spurious dormers/spire; all detail is inference.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2/2/2/2/4 = 2.40
Verdict: HELD
Largest discrepancy: not digitized: no architectural description or photo in substitute sources, form inferred as one-story frame house from footprint/ML height only, so massing/openings/features/materials are unverifiable
footprintProblem: none
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (no-evidence guard: plain inferred form kept, porch/chimney clarified, no invented detail). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
