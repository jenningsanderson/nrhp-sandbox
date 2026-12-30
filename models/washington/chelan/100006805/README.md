---
nrhp_ref: '100006805'
name: "Burke-Hill Apartments"
state: washington
county: Chelan
county_slug: chelan
city: "Wenatchee"
address: "119 South Okanogan Ave."
gers_id: 1795f33c-7f72-4f6b-8f6b-6cc85fb6b312
status: finished
publishable: true
held_reason: null
lon: -120.3135504
lat: 47.4211116
eave_m: 24.4
total_m: 25.6
quality_verdict: PASS
quality_mean: 3.5
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006805.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006805.pdf
---
# Burke-Hill Apartments (100006805)

NPS Text/Photos not digitized; substitute source used and labelled (see gaps). Overture 2026-12-16.0 footprint GERS `1795f33c-7f72-4f6b-8f6b-6cc85fb6b312`; sculpt origin = footprint
ring vertex-mean anchor [-120.3135504, 47.4211116]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
NPS not digitized. Substitute: 1930 6-story 80ft brick Art Deco carved sign 119 Okanogan. Overture h rejected.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.5, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Substitute bay inferred
- Deco simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
