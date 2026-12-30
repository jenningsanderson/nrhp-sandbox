---
nrhp_ref: '79001033'
name: "Rosemary Inn"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "SW of Port Angeles on Barnes Point"
gers_id: db01d072-f24c-475c-b95d-973dbef26cf8
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Merged core only; Arch/cabins omitted; Photo entrance not lodge"
lon: -123.7940383
lat: 48.0595026
eave_m: 4.6
total_m: 8.0
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001033.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001033.pdf
---
# Rosemary Inn (79001033)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `db01d072-f24c-475c-b95d-973dbef26cf8`; sculpt origin = footprint
ring vertex-mean anchor [-123.7940383, 48.0595026]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: lodge 110x45 1.5 shingle medium gable porches veranda stone fireplace 76win. Photo entrance arch. Footprint merged cabins; lodge sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}, mean 3.2, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged core only
- Arch/cabins omitted
- Photo entrance not lodge
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
