---
nrhp_ref: '80003944'
name: Sorensen, Fredrick Christian, House
state: utah
county: sanpete
city: Ephraim
address: E. Center St.
gers_id: aa758471-a585-4d10-b1b7-b2d9f8c25d1d
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.58572145
lat: 39.359510475
eave_height_m: 4.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003944
anchor:
  lon: -111.58572145
  lat: 39.359510475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b4f85e8d7de55bc04602b27c02ae43405c2cfb647be55bc0e1c6777302ae4340b52f455e7be55bc04a0f9e6406ae43400dfca8867de55bc01a8b016d06ae4340b4f85e8d7de55bc04602b27c02ae4340
  bbox:
  - -111.5857881
  - 39.3594498
  - -111.5856548
  - 39.3595711
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003944 — Sorensen, Fredrick Christian, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Adobe 1.5-story pair house, exceptionally long ~42 ft one-room-deep three-room-wide, gabled, rear lean-to, symmetrical facade three bays: outer single windows, central window-door-window cluster, internal ridge stove chimneys reflecting tripartite plan, pedimented heads, plastered. Photos p.1 viewed (long facade).

## Match decision

Score 38.4, dist 1.6 m, 151 m2, margin 14.6; accepted. Trace bbox 11.5x13.4 m; 42 ft long axis modelled E-W inset (orientation from facade/photo).
Anchor = footprint ring vertex-mean (-111.58572145, 39.359510475),
never the NRHP point [-111.58574699999997, 39.35958489400008]. Footprint 150.7 m2,
dist 1.6 m, score 38.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.0 m, total 6.4 m. Eave 4.0 m, ridge 6.4 m.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: rear lean-to shrunk and moved to north (rear) off the facade, symmetrical facade clarified (large outer windows + central window-door-window cluster, pedimented heads), tripartite ridge chimneys smaller, lean-to windows/band; long-axis orientation still inferred. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 80003944 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Exceptionally long 42 ft pair house is modelled but rear lean-to roof dominates one azimuth and symmetrical three-bay facade with central window-door-window cluster does not read; long-axis orientation vs 11.5x13.4 m trace is inferred.
footprintProblem: none
Fix instructions: Verify long-axis orientation, shrink lean-to, make outer windows + central cluster and tripartite ridge chimneys explicit.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Long pair-house facade now reads window-window-door-window-window with tripartite ridge chimneys and shrunken rear lean-to; adobe palette plausible, long-axis orientation still inferred from trace.
footprintProblem: none
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Long pair-house facade now reads window-window-door-window-window with tripartite ridge chimneys and shrunken rear lean-to; adobe palette plausible, long-axis orientation still inferred from trace. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
