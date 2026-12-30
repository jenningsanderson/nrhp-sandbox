---
nrhp_ref: '93000363'
name: "Aircraft Warning Service Observation Tower"
state: washington
county: Clallam
county_slug: clallam
city: "Agnew"
address: "216 Spring Rd."
gers_id: b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3
status: held
publishable: false
held_reason: "judge 2.9 footprint 2.0: Merged core only; Stair simplified"
lon: -123.2501851
lat: 48.102156
eave_m: 8.8
total_m: 10.6
quality_verdict: HELD
quality_mean: 2.9
footprint_fit: 2.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000363.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000363.pdf
---
# Aircraft Warning Service Observation Tower (93000363)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `b6366024-d2c0-4b8a-a42d-7fa34b5cb3f3`; sculpt origin = footprint
ring vertex-mean anchor [-123.2501851, 48.102156]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 8.5sq 3stage plank battens shingle top gable glazed top stair. Photo tall tower deck gable. Footprint 230 merged; tower center.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 2.5, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 2.0}, mean 2.9, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged core only
- Stair simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
