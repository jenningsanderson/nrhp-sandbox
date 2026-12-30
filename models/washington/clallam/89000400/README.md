---
nrhp_ref: '89000400'
name: "Masonic Temple"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "622 S. Lincoln St."
gers_id: 8d1711bb-c277-4439-bd81-a8db5ecaa3f0
status: finished
publishable: true
held_reason: null
lon: -123.4364843
lat: 48.1134301
eave_m: 11.6
total_m: 16.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000400.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000400.pdf
---
# Masonic Temple (89000400)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `8d1711bb-c277-4439-bd81-a8db5ecaa3f0`; sculpt origin = footprint
ring vertex-mean anchor [-123.4364843, 48.1134301]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Neoclassical rusticated block 55ft 100x80 shallow hip round casements entablature portico Corinthian. Photo temple portico ashlar. Main sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Capitals simplified
- Terrace omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
