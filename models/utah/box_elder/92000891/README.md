---
nrhp_ref: 92000891
name: Oregon Short Line Depot
state: utah
county: box_elder
city: Brigham City
address: 800 West and Forest St.
gers_id: 344f8e53-96bc-409d-858e-36948b140e2e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.02945208333334
lat: 41.51032769166667
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000891
anchor:
  lon: -112.02945208333334
  lat: 41.51032769166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000eccf8fd0e0015cc0cb8fae8850c14440818f66d1e0015cc0748de09057c1444050471163e3015cc02cc7759d57c1444050471163e3015cc00a3f822c55c14440cd09359ee3015cc03434f9c154c14440d3252da6e3015cc07c2eae4c53c1444038ee3955e3015cc0ca6fd1c952c1444032d2414de3015cc02493f88150c1444044ca051de3015cc0b952cf8250c14440090e7915e3015cc00ee7d0d84dc14440ceb6e402e1015cc05be03ce64dc144407bb889ffe0015cc04e12a68350c14440eccf8fd0e0015cc0cb8fae8850c14440
  bbox:
  - -112.0295196
  - 41.5101882
  - -112.0293466
  - 41.5104863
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

# 92000891 — Oregon Short Line Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1907 Oregon Short Line Depot: one-story rock-faced concrete-block Arts & Crafts/Craftsman depot 38x98 ft, long N-S rectangle, large projecting bay west, main passenger entrance east tall double door under round-arch window, large sweeping multiple-hip roof, dormers, overhanging eaves with wooden brackets, corbelled brick chimney NW, original wood sash, half-height baggage windows south end. Photo p.1 viewed (E facade).

## Match decision

Top candidate named 'Brigham City Depot', 1.6 m, score 38.4, 412 m2 vs documented 38x98 ft=346 m2 + bay, margin 20.0; accepted.
Anchor = footprint ring vertex-mean (-112.02945208333334, 41.51032769166667),
never the NRHP point [-112.02934266199998, 41.510256523000066]. Footprint 412.3 m2,
dist 1.6 m, score 38.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Brigham City Depot. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.6 m. Eave 4.6/hip ridge 8.6 m from photo (prominent roof, attic inside); Overture height 5.04 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Seated corbelled chimney on the NW roof slope (base lowered into the slope, corbel table added — no longer floating); deep bracketed eaves both long sides; projecting west bay pushed out with bay windows; tall east double door under round-arch window enlarged; half-height baggage windows at south end.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 92000891

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Long depot, sweeping hip roof, bay and dormers read, but chimney floats detached above roof in render; bracketed overhanging eaves and round-arch east entrance weak.

Fixes (next round, stage 5+): Seat corbelled chimney on NW roof slope; deep bracketed eaves; projecting west bay; tall double door under round-arch window east; half-height baggage windows south.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3/3/3/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Sweeping hip roof dominates; projecting bay/dormers/bracketed eaves and round-arch east entrance weak, openings sparse.
footprintProblem: none

Justification: Chimney now seated on NW slope (floating-chimney regression fixed); baggage windows present. Below bar.
