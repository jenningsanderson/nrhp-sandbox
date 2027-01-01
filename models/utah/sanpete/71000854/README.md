---
nrhp_ref: '71000854'
name: Manti Temple
state: utah
county: sanpete
city: Manti
address: N edge of Manti, on U.S. 89
gers_id: 496fa696-1b85-4a04-b8a1-46a8f9eb3032
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.63392440465117
lat: 39.27307448139535
eave_height_m: 17.0
total_height_m: 38.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000854.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000854.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000854
anchor:
  lon: -111.63392440465117
  lat: 39.27307448139535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002c0000002ae44a3d8be85bc0c7b13f9afba243409b5775568be85bc025c8adeefda24340883fd4c78de85bc0ae4f94dffda24340cf1c48cd8de85bc0172829b000a343404076cd9a8ee85bc0d666adb200a343409fac18ae8ee85bc070dd83c602a343403f28deb790e85bc0ab9910ce02a34340036c51b090e85bc09aaa20ab00a34340c279275591e85bc0fab2599a00a3434098cc672f91e85bc09deada28fca24340e57a809392e85bc04ff16e1bfca24340bbe4c97f92e85bc0cfdc43c2f7a2434073d30be393e85bc0bd9f64bcf7a24340e41824d893e85bc082453470f6a243406d2a413594e85bc07008556af6a243403d8f9b2b94e85bc0248bea63f4a24340e5ab2ef191e85bc09b030473f4a243407a6b05f291e85bc0309b00c3f2a243407e05c47f95e85bc03ca5deaef2a2434060a7fd7b95e85bc0ae049ceff1a24340a7c6f07d96e85bc0de8838e7f1a243405a40b2ca96e85bc02b2680acf1a24340d6ebccf396e85bc025694826f1a2434018963fdf96e85bc0f02774a8f0a2434089ad45b096e85bc044caaa63f0a2434054f6a79e96e85bc0e4654d2cf0a24340b257699c97e85bc002ad0a1ef0a24340f418e59997e85bc06379fc83eda2434095b7239c96e85bc033f55f8ceda2434089db57d496e85bc05d18e945eda24340e2f5aadf96e85bc08de43cadeca243404803d3c496e85bc09f69d322eca243403c86c77e96e85bc0f810f9d3eba243407e1ccd9195e85bc00a4ed8d9eba243402b1e728e95e85bc07c7f83f6eaa243403a5d71cc8de85bc0d526a9a7eaa24340c90050c58de85bc0ffb9c381eba24340358ccc6d8ce85bc0e144f46beba243406be745378ce85bc0cf071566eba24340245289a18be85bc0e1720690eba243409b85877a8be85bc03d9171d6f1a243400cc803368ce85bc01312c4d4f1a2434083fb010f8ce85bc04d0460f2f5a243402ae44a3d8be85bc0c7b13f9afba24340
  bbox:
  - -111.6342536
  - 39.2727861
  - -111.6334985
  - 39.2735231
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 71000854 — Manti Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Manti Temple: oolite limestone temple on hill, twin towers each end (east pair taller with bell-shaped/Victorian roofs, west pair), steep gabled central block, tall arched windows in tiers, corner turrets/buttresses, entrance stairs, annex west/north. Photos p.1 viewed (east front, dominating tower). Signature towers modelled full scale.

## Match decision

Named 'Manti Utah Temple', score 110.7, point-in-footprint, 3173 m2, margin 96; accepted. Trace 65x81.5 m includes annex/terraces; temple block modelled inset at documented massing, annex low wing only.
Anchor = footprint ring vertex-mean (-111.63392440465117, 39.27307448139535),
never the NRHP point [-111.63381035599997, 39.27300845900004]. Footprint 3172.9 m2,
dist 0.0 m, score 110.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Manti Utah Temple. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 17.0 m, total 38.0 m. Main eave 17 m, east towers to 34 m (temple ~100+ ft towers) scaled from photo vs 81 m trace length; Overture ML height 10 m disregarded.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: east towers raised dominant (33 m walls, bell caps to 44 m + finials, tier bands, tall arched windows) vs west 24/32 m, steepened central gable, corner turrets, stepped buttresses, broad entrance stairs with cheek walls, annex band/windows; temple inset in trace. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 71000854 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Twin-tower temple reads as long low block with four conical-capped turrets: east pair is not taller/dominant with bell-shaped roofs, entrance stairs/corner turrets/buttresses and annex are understated vs photo. Trace 3173 m2 includes annex/terraces.
footprintProblem: too-big
Fix instructions: Raise and differentiate east towers with bell/Victorian caps, steepen central gable, add tiered arched windows, stairs, buttresses and annex; keep temple inset in trace.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: East twin towers now taller/dominant with bell caps, west turrets smaller, tiered arched windows, entrance stairs, buttresses and annex read against photo; 32.7x52.6 m footprint still includes annex/terraces in 3173 m2 trace.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: East twin towers now taller/dominant with bell caps, west turrets smaller, tiered arched windows, entrance stairs, buttresses and annex read against photo; 32.7x52.6 m footprint still includes annex/terraces in 3173 m2 trace. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
