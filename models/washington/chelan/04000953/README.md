---
nrhp_ref: '04000953'
name: "Wenatchee Fire Station #1"
state: washington
county: Chelan
county_slug: chelan
city: "Wenatchee"
address: "136 S. Chelan Ave."
gers_id: 93b233f3-8d4b-46a5-b0a7-8d693ad6c995
status: finished
publishable: true
held_reason: null
lon: -120.3123234
lat: 47.4213467
eave_m: 8.2
total_m: 9.4
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000953.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000953.pdf
---
# Wenatchee Fire Station #1 (04000953)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `93b233f3-8d4b-46a5-b0a7-8d693ad6c995`; sculpt origin = footprint
ring vertex-mean anchor [-120.3123234, 47.4213467]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2 brick commercial flat parapet storefront paired upper. Photo brick corner storefront.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Storefront simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
