---
nrhp_ref: '78002691'
name: Spring City School
state: utah
county: sanpete
city: Spring City
address: Off UT 117
gers_id: 3254c9b6-d328-4b8c-b140-f41f7670a05d
overture_version: 2
status: finished
held_reason: null
identity_held: false
lon: -111.49372364166668
lat: 39.477735466666665
eave_height_m: 8.6
total_height_m: 14.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002691
anchor:
  lon: -111.49372364166668
  lat: 39.477735466666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000c4edd0b098df5bc08fe3874a23bd434071c4ffc297df5bc077a1b94e23bd43403b246bc397df5bc0f44cd47723bd4340657506a197df5bc0890cab7823bd434024b48aa397df5bc0645ea2d524bd4340710cb73297df5bc08edd4fd724bd43404da9013997df5bc0ce925bee27bd43400051d5a997df5bc00f54d7eb27bd4340be8f59ac97df5bc0fde2ad4e29bd43405f9e29cf97df5bc06823d74d29bd434029fe94cf97df5bc09731aab129bd43401d0824bc98df5bc01ab4a1ac29bd4340e7678fbc98df5bc074e5fdc929bd434082f80a1c9adf5bc062a81ec429bd4340b7989f1b9adf5bc00877c2a629bd43406926ce409bdf5bc0f739e3a029bd4340d466f73f9bdf5bc07a32a42f29bd4340aa5a77989bdf5bc050b3f62d29bd43401ca08f8d9bdf5bc053b131af23bd434045ac0f359bdf5bc07d30dfb023bd4340b1ec38349bdf5bc06b69c93e23bd4340a5b7e45d9adf5bc05327fb4223bd4340db57795d9adf5bc08fb5752623bd4340c4edd0b098df5bc0ca71022e23bd4340c4edd0b098df5bc08fe3874a23bd4340
  bbox:
  - -111.4938718
  - 39.4776352
  - -111.4936034
  - 39.4778378
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002691 — Spring City School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

2.5-story brick school 1899, rectangular hipped roof, stepped gables side facades + stepped front parapet, pattern-brick door/window/cornice detail, projecting round-arch entrance canopy with balcony above + segmental-arch balcony door, round-arch windows in stepped parapet breaking eave, small bell tower framed by two corbelled patterned chimneys. Photos p.1 viewed (front corner, bell tower).

## Match decision

Named 'Old Spring City School', score 112.5, point-in-footprint, 466 m2, margin 75.9; accepted. Trace 23.1x22.4 m; school modelled inset.
Anchor = footprint ring vertex-mean (-111.49372364166668, 39.477735466666665),
never the NRHP point [-111.49373331599998, 39.477765960000056]. Footprint 466.5 m2,
dist 0.0 m, score 112.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Old Spring City School. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 14.2 m. Eave 8.6 m 2.5-story, hip top 11.4 m, bell tower 12.6 m from photo.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: stepped front and side parapets rebuilt, projecting round-front entrance canopy with balcony/rail/columns, parapet arch windows breaking eave, taller bell tower (15 m) flanked by patterned banded chimneys, hip lowered. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 78002691 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Signature school features are missing: stepped side gables/front parapet, round-arch entrance canopy with balcony, parapet windows breaking eave, and small bell tower between corbelled chimneys read as squat roof block under a huge hip.
footprintProblem: none
Fix instructions: Rebuild front/side stepped parapets, projecting round-arch canopy + balcony, proper bell tower flanked by patterned chimneys; reduce hip dominance.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Stepped front/side parapets, round-arch entrance canopy with balcony, parapet windows and bell tower between patterned chimneys now read; hip roof still slab-like and massing squat/wide vs photo, tan brick plausible.
footprintProblem: none
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: Stepped front/side parapets, round-arch entrance canopy with balcony, parapet windows and bell tower between patterned chimneys now read; hip roof still slab-like and massing squat/wide vs photo, tan brick plausible. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
