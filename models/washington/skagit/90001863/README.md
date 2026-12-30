---
nrhp_ref: '90001863'
name: "Bethsaida Swedish Evangelical Lutheran Church Parsonage"
state: washington
county: Skagit
county_slug: skagit
city: "La Conner"
address: "1754 Chilberg Rd., Pleasant Ridge"
gers_id: c6f4ac83-c2d3-4728-8600-e106562d4d02
status: finished
publishable: true
held_reason: null
lon: -122.4435247
lat: 48.3912533
eave_m: 6.4
total_m: 8.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001863.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001863.pdf
---
# Bethsaida Swedish Evangelical Lutheran Church Parsonage (90001863)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `c6f4ac83-c2d3-4728-8600-e106562d4d02`; sculpt origin = footprint
ring vertex-mean anchor [-122.4435247, 48.3912533]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2-story 32x26 granite hip wing L sunroom drop siding 2 chimneys paired. Photo 2-story porch hip dormer lattice.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Wing junction approx
- Lattice simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
