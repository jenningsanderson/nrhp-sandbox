---
nrhp_ref: 08000384
name: Manti Motor Company Building
state: utah
county: sanpete
city: Manti
address: 87 N. Main St.
gers_id: 78751722-bd9a-4336-8252-24a7b346f06f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.6373927
lat: 39.26652062
eave_height_m: 5.2
total_height_m: 5.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000384
anchor:
  lon: -111.6373927
  lat: 39.26652062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a634513ac7e85bc088d860e124a24340eb44381ccce85bc0ed139bea24a24340d3026a20cce85bc00882b68b1fa24340d88b570fcee85bc0f03fe88f1fa24340c0498913cee85bc0997c58141ba2434050f00346cde85bc06ffdaa121ba2434050f00346cde85bc035a9b23918a243404ccfaa85c8e85bc0d06d783018a2434064117981c8e85bc0ce05e4011ba243408ef2823ec7e85bc010c75fff1aa24340a634513ac7e85bc088d860e124a24340
  bbox:
  - -111.6375779
  - 39.2663632
  - -111.6371599
  - 39.2667516
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000384 — Manti Motor Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story one-part block commercial auto building 1916, flat roof, original 50x116 ft, c.1920 south brick addition set back 21 ft (29x32 ft), later stucco west addition; east facade three irregular bays, central wide showroom entrance, secondary north door, wood storefront with transoms, corbelled brick piers, sign panel above transoms, parapet projections center/ends; large 8/12 windows south/west shop elevations. Photos PDF not digitized; Text Section 7 + figures read, facade inferred from text (labelled).

## Match decision

Score 35.3, dist 4.7 m, 1250 m2, margin 12.4; accepted with oversize trace (36x42.9 m incl. pergola/parking/merging). Documented volumes modelled inset, trace not filled.
Anchor = footprint ring vertex-mean (-111.6373927, 39.26652062),
never the NRHP point [-111.63736689599995, 39.26632092600005]. Footprint 1249.9 m2,
dist 4.7 m, score 35.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 5.9 m. Flat roof/parapet 5.2 m, parapet projections 5.9 m, one-story showroom proportion.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: strengthened three-bay east showroom (wider glass/entrance, transoms, mullions, bulkheads), proud corbelled piers/parapet projections, larger sign panel, south-addition band/setback pier; documented volumes kept inset, flat roofs flat. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 08000384 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: No digitized photos; inferred east showroom facade is generic flat blocks with weak sign panel/parapet projections/corbelled piers, and 1250 m2 trace is merged/oversize (pergola/parking) vs documented 50x116 ft + additions.
footprintProblem: merged
Fix instructions: Keep documented volumes inset, do not fill trace; strengthen three-bay east facade, central showroom entrance/transoms, parapet projections and south addition setback from Section 7 figures.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: No digitized photos; east three-bay showroom facade/piers/sign recess strengthened and beige brick correct, but 32.6x23.1 m L-volume does not match documented 50x116 ft main block plus set-back south/west additions and merged trace (pergola/parking) remains.
footprintProblem: merged
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: No digitized photos; east three-bay showroom facade/piers/sign recess strengthened and beige brick correct, but 32.6x23.1 m L-volume does not match documented 50x116 ft main block plus set-back south/west additions and merged trace (pergola/parking) remains. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
