---
nrhp_ref: '92000283'
name: "St. Andrews Episcopal Church"
state: washington
county: Chelan
county_slug: chelan
city: "Chelan"
address: "120 E. Woodin Ave."
gers_id: 7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b
status: finished
publishable: true
held_reason: null
lon: -120.0184294
lat: 47.8396813
eave_m: 4.2
total_m: 8.6
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000283.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000283.pdf
---
# St. Andrews Episcopal Church (92000283)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `7b08bfa4-ebc9-43f9-a3e9-bca1dbfd1e0b`; sculpt origin = footprint
ring vertex-mean anchor [-120.0184294, 47.8396813]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1.5 steep cross dormer porch brick piers chimney. Photo steep wide dormer porch brick.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Cross gable approx
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
