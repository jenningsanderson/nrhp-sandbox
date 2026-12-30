---
nrhp_ref: '77001358'
name: "Skagit City School"
state: washington
county: Skagit
county_slug: skagit
city: "Mount Vernon"
address: "3.5 mi. S of Mount Vernon on Moore Rd."
gers_id: febf5d98-764c-48f8-9749-725a23164aff
status: finished
publishable: true
held_reason: null
lon: -122.3677126
lat: 48.3700238
eave_m: 4.2
total_m: 9.2
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001358.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001358.pdf
---
# Skagit City School (77001358)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `febf5d98-764c-48f8-9749-725a23164aff`; sculpt origin = footprint
ring vertex-mean anchor [-122.3677126, 48.3700238]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1 L steep gables piers crawl addition shiplap belfry 30ft hipped porch ribbon. Photo gable belfry porch.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Bell missing
- Posts base
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
