---
nrhp_ref: 02001738
name: Holst, Christian and Annie, House
state: utah
county: box_elder
city: Brigham City
address: 495 S 200 E
gers_id: 393cda11-4c54-464d-a9f3-02b9260065f9
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01243681666666
lat: 41.5009219
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001738
anchor:
  lon: -112.01243681666666
  lat: 41.5009219
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000002846adecc005cc07b4908fb1bc044409e680d94ca005cc0bc0a84f81bc044403f49cb92ca005cc073f0f1ae1fc04440fd25f3d9cb005cc008b0c8af1fc04440c7855edacb005cc08b4c65f61ec04440a36428ddcc005cc0b5cb12f81ec0444002846adecc005cc07b4908fb1bc04440
  bbox:
  - -112.0125042
  - 41.5008536
  - -112.0123641
  - 41.500967
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001738 — Holst, Christian and Annie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1878/1915 one-and-one-half-story frame hall-and-parlor house, wooden drop siding, classical/Greek Revival details, cornice returns, pedimented window heads; west facade four-panel door with transom flanked by two 1/1 double-hung windows, gabled asphalt roof with two corbelled brick end-wall chimneys, 1915 rear ell doubling size with roof overhang forming long north/south porches. Photos p.1 viewed (historic c.1901 SW view).

## Match decision

Top candidate 2.4 m, score 37.6, 133 m2, margin 13.8; accepted.
Anchor = footprint ring vertex-mean (-112.01243681666666, 41.5009219),
never the NRHP point [-112.01246968799995, 41.50096688200006]. Footprint 133.3 m2,
dist 2.4 m, score 37.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.4 m. Eave 4.6/ridge 7.4 m from photo proportion (1.5-story frame, tall gable); Overture height 4.08 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Solid shed porch roofs north and south of the rear ell on enlarged posts tied to the ell; cornice returns; pedimented window heads; west door transom and paired 1/1 windows enlarged/regularised.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 02001738

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.5, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.10)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Tall gable, end chimneys and rear ell read, but long north/south porch roofs/columns are spindly and detached-looking; west door/transom + paired 1/1 windows sparse.

Fixes (next round, stage 5+): Solid porch roof overhangs with posts tied to ell; cornice returns, pedimented window heads; regular west-facade openings.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: North/south porch roofs read but posts remain spindly; west door/transom and paired windows sparse.
footprintProblem: none

Justification: End chimneys, rear ell, cornice returns verified; no regression. Below bar.
