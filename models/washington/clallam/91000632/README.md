---
nrhp_ref: '91000632'
name: "Sequim Opera House"
state: washington
county: Clallam
county_slug: clallam
city: "Sequim"
address: "119 N. Sequim Ave."
gers_id: e9906eac-78c7-4053-9d43-ea7018b94f7f
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Merged core only; Hip/gable layered"
lon: -123.1026705
lat: 48.0800789
eave_m: 7.2
total_m: 9.8
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000632.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000632.pdf
---
# Sequim Opera House (91000632)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `e9906eac-78c7-4053-9d43-ea7018b94f7f`; sculpt origin = footprint
ring vertex-mean anchor [-123.1026705, 48.0800789]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2 wood 60x110 hip pent clapboard paired upper storefront. Photo clapboard gable storefront. Footprint merged; core sub-rect layered roof.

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
- Hip/gable layered
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
