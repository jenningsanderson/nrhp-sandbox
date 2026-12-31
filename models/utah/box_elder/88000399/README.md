---
nrhp_ref: 88000399
name: Box Elder County Courthouse
state: utah
county: box_elder
city: Brigham City
address: 1 N. Main St.
gers_id: f7116abb-0859-4c0c-9cb0-5cfc040f76ab
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01496874761904
lat: 41.51032700952381
eave_height_m: 9.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000399.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000399.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000399
anchor:
  lon: -112.01496874761904
  lat: 41.51032700952381
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000016000000719b5f83f4005cc0e73a8db454c14440f41d577ef4005cc07a7e62ae56c144402abeeb7df4005cc033e609df56c144404c9f67fdf7005cc027dc2bf356c14440875bf404f8005cc0e14f430a54c144404569caa9f8005cc0344e9e0d54c144403948e3abf8005cc0cf2c095053c144402d27fcadf8005cc0d61d8b6d52c14440220615b0f8005cc0477d48ae51c14440aaa404b3f8005cc01256197c50c14440f8e52730f8005cc05417957950c1444069424937f8005cc0f676f0b84dc14440b35cdb80f4005cc0d80121a34dc14440a11ffc7af4005cc06ca11ae54fc14440a783abf2f3005cc019a3bfe14fc144400dab7823f3005cc09c25b7dc4fc14440c604ebeef0005cc0e3eb21d04fc144404987e2e9f0005cc0a7295d5551c1444061c9b0e5f0005cc01df8623953c144400ecb55e2f0005cc05e85949f54c1444049e30632f1005cc0870442a154c14440719b5f83f4005cc0e73a8db454c14440
  bbox:
  - -112.0151794
  - 41.5101818
  - -112.0147024
  - 41.510466
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000399 — Box Elder County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Box Elder County Courthouse: 1910 two-story Neo-classical brick front addition on raised basement, broad west facade, centered projecting portico four large fluted columns, broad granite stair, low hip roof with balustrade, central domed clock tower; 1857 rear wing two-story stuccoed adobe, hip roof, five evenly spaced windows each floor north/south. Photo p.1 viewed (west side). Small c.1960 rear additions not modelled separately.

## Match decision

Point-in-footprint named exactly, score 115, 903 m2, margin 84.9; accepted. Trace is whole courthouse complex; both historic sections modelled.
Anchor = footprint ring vertex-mean (-112.01496874761904, 41.51032700952381),
never the NRHP point [-112.01501329399997, 41.51040195500008]. Footprint 903.1 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Box Elder County Courthouse. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 9.0 m, total 16.5 m. Eave 9.0/hip 11.5, domed clock tower 16.5 m from photo proportion; Overture height 9.73 m near eave/tower base.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Built full projecting west portico (four enlarged fluted columns at U0−1.25, entablature/pediment/podium, broad granite stair widened to 6.8 m); domed clock tower enlarged/raised (drum to 14.2 m, dome to 17.8 m, TOTAL updated) with clock faces on four sides and cornice ring; balustrade completed on all sides of the hip roof; 1857 stucco rear wing distinguished in light trim material from the 1910 brick front (five windows/floor/side retained).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 88000399

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 2.5, openings/bays 2.5, features 1.5, materials/color 3.0, footprint fit 3.0 (mean 2.50)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Largest failure in tranche: centered portico with four fluted columns, broad granite stair, balustraded hip roof and domed clock tower barely exist in render; model reads as two flat slabs, rear wing dominating.

Fixes (next round, stage 5+): Build full west portico (4 columns, pediment, broad stair); domed clock tower well above hip roof with balustrade; distinguish 1910 brick front from 1857 stucco rear wing (five windows/floor/side).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3.5/3/3 = 3.20
Verdict: HELD
Largest discrepancy: West portico/stair now exist (rot1/rot2, hidden in SE) but columns are small vs monumental photo portico; domed clock tower squat, roof slabs dominate.
footprintProblem: none

Justification: Balustrade, clock faces, brick/stucco wing distinction landed; no regression. Below bar.
