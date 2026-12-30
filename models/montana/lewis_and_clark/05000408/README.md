---
nrhp_ref: 05000408
name: Armitage, Joshua and Martha, House
state: montana
county: Lewis and Clark
city: Helena
address: 1117 East Broadway
gers_id: ab334da4-b814-4b84-8ddb-99f58ac975d3
status: finished
publishable: true
held_reason: null
lon: -112.02101922
lat: 46.5843466
eave_height_m: 4.64
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000408.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000408.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000408
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.02101922
  lat: 46.5843466
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000f000000d9c81a9a57015cc03d5464becd4a4740df3d9bb058015cc0ea5509bbcd4a47404a7ec4af58015cc02cbb6070cd4a4740c0971d3d59015cc0023cb36ecd4a474038f92d3a59015cc01b84b9ddcb4a474073fad57759015cc086c4e2dccb4a4740b4bb517559015cc05da79196ca4a4740a339573959015cc0f2666897ca4a4740af5a3e3759015cc07baccf8bc94a47408cb8a57a57015cc022a98592c94a47404af7297d57015cc0807d74eaca4a4740aae8595a57015cc0153d4bebca4a47409ec7725c57015cc015addc0bcc4a474086cabf9657015cc080ed050bcc4a4740d9c81a9a57015cc03d5464becd4a4740
  bbox:
  - -112.0210857
  - 46.5842757
  - -112.0209566
  - 46.5844038
  index_anchor_offset_m: 1.62
---

# 05000408 Armitage, Joshua and Martha, House — sculpting candidate (rebuild)

1117 East Broadway, Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story rectangular wood-frame house"; "roofline is gabled toward the facade
  (north) and hipped at the rear (south) with protruding, gabled bays on the north,
  east, and west sides"; north bay "more than half the width of the house".
- Porch: "Four, square, wooden columns support its deck (flattopped, hipped) roof and
  effectively divide the porch into three bays"; west bay enclosed, pair of nine-light
  fixed windows north + single west; balustrade circles deck roof = balcony.
- "single, large picture window is centered in the bay at the first story level, and
  features a full-width transom above"; east elevation three bays; rear centered
  enclosed shed-roofed porch; pedimented gables, boxed eaves, Neoclassical influence.

## Materials
Warm-grey clapboard (hue not in text, B/W photos — labeled inference), white/cream
trim, dark asphalt roof, dark glass accent.

## Anchor / footprint
GERS ab334da4-b814-4b84-8ddb-99f58ac975d3, anchor (-112.0210192, 46.5843466) verified.
Axis-aligned footprint x[-5.09,4.79] y[-7.84,6.32]; main/bays inside it. Porch absent
from OSM footprint, built proud north to y=8.9 (depth inferred from photos, flagged);
rear porch proud south likewise. Heights eave 6.35/ridge 8.9 inferred (ML 4.64 below
two-story eave, rejected).

## Stages / improvements
1. Massing: main gable-north/hip-south, N/E/W gabled bays, rear porch.
2. Openings: 4-column porch, enclosed west bay 9-light windows, picture window, door.
3. Refinement: balcony balustrade, boxed-eave bands, transom, chimney, steps.

## Gaps
Door position within north bay inferred; terrace/retaining wall not modeled;
foundation height simplified; nine-light grids simplified to mullions.

## Judge reviews

# JUDGE - 05000408 Armitage, Joshua and Martha, House (tranche C)

Independent blind critical judge; sculptor 91207d39-e19f-4f52-9340-e82ad4bf1228.
Rubric (scored from nomination text/photos + renders + footprint/anchor registry
BEFORE reading sculptor README claims; z-buffer re-render used because the
painter-sorted iteration-3.png occludes windows/storefronts that exist in geometry):
Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5.
Pass bar: footprint >=3, no category <3, mean >=3.5.
No overwrite: models-by-gers/ and county index.yaml untouched; sculpt.py and
candidate.gltf untouched. Judge additions only: JUDGE.md, iteration-4-judge.png,
and where noted judge_stage4.py + candidate-judge.gltf.

## Blind scores (stage 3)
Footprint 3.5 | Massing 3.5 | Openings 3.5 | Detail 3.5 | Mean 3.500
Gable-north/hip-rear, N/E/W bays, 4-column porch with enclosed west bay + balcony, picture window read. Porch deck roof flat vs flattopped-hipped text.

## Sculptor-claim check (after blind scoring)
Claims align; porch proud of footprint flagged, door position inferred.

## Stage-4 largest fix
No geometry fix; z-buffer verification render. Borderline pass - largest residual porch roof form.

## Final verdict
Final scores F/M/O/D: 3.5 / 3.5 / 3.5 / 3.5 = 3.50
**PASS (borderline)**
