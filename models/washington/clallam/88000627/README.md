---
nrhp_ref: '88000627'
name: "Dungeness School"
state: washington
county: Clallam
county_slug: clallam
city: "Dungeness"
address: "657 Towne Rd."
gers_id: 8c21eaa8-9dd9-43d9-8d45-e942f0506585
status: finished
publishable: true
held_reason: null
lon: -123.1284223
lat: 48.142735
eave_m: 7.0
total_m: 11.8
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000627.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000627.pdf
---
# Dungeness School (88000627)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `8c21eaa8-9dd9-43d9-8d45-e942f0506585`; sculpt origin = footprint
ring vertex-mean anchor [-123.1284223, 48.142735]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2 frame drop L orig+wing gable porch banks 6/6 belfry. Photo white school belfry banks.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Dome pyramid
- Junction approx
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
