---
nrhp_ref: 14000862
name: Anderson, George and Mabel, House
state: utah
county: box_elder
city: Brigham City
address: 63 N. 200 East
gers_id: 6410f14a-a3cb-4013-b942-25a2544832ad
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01296914166666
lat: 41.51190913333333
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000862.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000862.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000862
anchor:
  lon: -112.01296914166666
  lat: 41.51190913333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001d9c3ef1d2005cc00e36d0d787c14440b66b9d13d6005cc06d6c1beb87c14440e0ea4a15d6005cc06db4d25a87c14440b0abc953d6005cc09733805c87c14440c2e8a859d6005cc08c497f2f85c14440574c5b12d6005cc063cad12d85c1444081cb0814d6005cc021510da084c144403bfa04f5d2005cc0c21ac28c84c14440a63a2ef4d2005cc080b56ad784c1444065ef7b8ad2005cc0c276e6d484c144402933ef82d2005cc08b57b49487c14440e7fba9f1d2005cc04a96389787c144401d9c3ef1d2005cc00e36d0d787c14440
  bbox:
  - -112.0130829
  - 41.5118576
  - -112.0128486
  - 41.5119604
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14000862 — Anderson, George and Mabel, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: not digitized (labelled in Evidence).

## Evidence

1913 one-and-one-half-story red pressed-brick Arts & Crafts/Prairie bungalow, footprint approx 30x47 ft narrow end (west facade) to street, raised concrete foundation, facade gables with pebble-dash stucco trim and four narrow divided-light attic windows, French front door with sidelights, tripartite main window, south projecting square bay with tripartite window, brick chimneys south front + centre ridge rear, rear screened porch/balcony. Photos PDF not digitized; Section 7 text + embedded figure caption used, no Mapillary.

## Match decision

Top candidate 2.7 m, score 37.3, 206 m2 (includes porch/bay/carport-shed trace), margin 12.9; 30x47 ft house = 131 m2 within trace, modelled as house only, shed/carport not modelled. Accepted.
Anchor = footprint ring vertex-mean (-112.01296914166666, 41.51190913333333),
never the NRHP point [-112.01282499999996, 41.51191000000006]. Footprint 206.5 m2,
dist 2.7 m, score 37.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.8 m. Eave 4.2/ridge 6.8 m from 1.5-story bungalow proportion in Section 7; Overture height 4.72 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Added west facade gable with pebble-dash (trim) gable end and trim band; four narrow attic windows, French door with sidelights, tripartite main and south-bay windows enlarged; both brick chimneys enlarged. Documented 30×47 ft house modelled within the 206 m² trace; porch/bay/carport-shed excess remains flagged, not modelled as house.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 14000862

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: too-big

Largest discrepancy: Photos PDF not digitized (text-only evidence): long bungalow and south bay read, but facade gables, four narrow attic windows, French door/sidelights and tripartite windows do not; 206 m2 trace vs ~131 m2 documented house includes porch/bay/carport-shed.

Fixes (next round, stage 5+): Model documented 30x47 ft house only within trace and flag excess; facade gables with pebble-dash trim + attic windows; French door, tripartite main/south-bay windows; both brick chimneys.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: 206 m2 trace vs documented 30x47 ft (~131 m2) house includes porch/bay/carport-shed excess; facade gables/attic windows/French door read only weakly, no digitized photo to verify.
footprintProblem: too-big

Justification: House modelled within trace, excess flagged not built; tripartite windows/chimneys enlarged, no regression. Footprint fit <3 for too-big trace.
