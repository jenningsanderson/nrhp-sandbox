---
nrhp_ref: '82004286'
name: "Burlington Carnegie Library"
state: washington
county: Skagit
county_slug: skagit
city: "Burlington"
address: "901 Fairhaven St."
gers_id: 2c0dbefd-8f7e-40ad-8430-380ddd036a40
status: finished
publishable: true
held_reason: null
lon: -122.3229757
lat: 48.4756772
eave_m: 5.4
total_m: 7.6
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004286.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004286.pdf
---
# Burlington Carnegie Library (82004286)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `2c0dbefd-8f7e-40ad-8430-380ddd036a40`; sculpt origin = footprint
ring vertex-mean anchor [-122.3229757, 48.4756772]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: hip 1+basement stucco brick spandrel central gable entry trios. Photo stucco Carnegie arched entry hip.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Spandrel simplified
- Basement inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
