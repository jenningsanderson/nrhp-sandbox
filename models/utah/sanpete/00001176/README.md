---
nrhp_ref: '00001176'
name: Wales Co-operative Mercantile Institution
state: utah
county: sanpete
city: Wales
address: 150 N. State St.
gers_id: f1db7e72-08ef-492e-b6ce-653b9981326c
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.634834
lat: 39.487564
eave_height_m: 4.8
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001176.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001176.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001176
anchor:
  lon: -111.634834
  lat: 39.487564
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000053cbd6faa2e85bc0e175a2c96abe43404177eee2a2e85bc0de54490966be43407366bb429fe85bc0193fe83466be434085baa35a9fe85bc01d6041f56abe434053cbd6faa2e85bc0e175a2c96abe4340
  bbox:
  - -111.6349475
  - 39.4874889
  - -111.6347205
  - 39.4876391
publishable: true
footprint_problem: too-big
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

# 00001176 — Wales Co-operative Mercantile Institution

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story brick Victorian Eclectic false-front co-op store, east facade with rectangular storefront, recessed entry, glass storefronts + double doors, brick corbelled cornice, dentils, flat sign panel; behind facade painted-brick gable building, c.1926 rear addition with hipped rear roof, clerestory + double-hung windows at rear, two rear chimneys, ~14 ft walls. Photos p.1 viewed (false front).

## Match decision

Score 38.3, dist 1.7 m, 305 m2, margin 14.6; accepted. Trace 19.5x16.6 m includes rear shed footprint; historic store modelled inset, shed omitted.
Anchor = footprint ring vertex-mean (-111.634834, 39.487564),
never the NRHP point [-111.63496158199996, 39.487639580000064]. Footprint 305.0 m2,
dist 1.7 m, score 38.3, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.0 m. Eave/false-front 4.8 m (~14 ft walls + parapet); gable ridge 7.0 m behind facade from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: raised false front to 6.9 m hiding lowered gable, widened storefronts, recessed-entry piers/transom, larger sign panel, dentil row, bulkheads/mullions, smaller rear chimneys. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 00001176 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: False front is too low: gabled roof dominates behind it, unlike photo where tall rectangular false front with corbelled cornice/dentils/sign panel hides roof; storefront/recessed entry read poorly.
footprintProblem: too-big
Fix instructions: Raise false-front parapet well above eave, suppress visible gable from east, widen glass storefronts around recessed double doors, add sign panel/dentil band; trace includes rear shed.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Trace still includes rear shed/hipped rear addition, so footprint is oversize; false front now rises above eave with sign panel/dentil band, wide glass storefronts flank recessed double doors, side clerestory+double-hung rhythm matches Section 7, painted-brick palette correct.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Trace still includes rear shed/hipped rear addition, so footprint is oversize; false front now rises above eave with sign panel/dentil band, wide glass storefronts flank recessed double doors, side clerestory+double-hung rhythm matches Section 7, painted-brick palette correct. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
