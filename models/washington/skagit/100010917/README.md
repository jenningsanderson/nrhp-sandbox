---
nrhp_ref: '100010917'
name: "Hoogdal School"
state: washington
county: Skagit
county_slug: skagit
city: "Sedro Woolley"
address: "22159 Grip Road"
gers_id: 85c7a44c-fbb3-47b6-b945-cd1199fc850f
status: finished
publishable: true
held_reason: null
lon: -122.258436
lat: 48.5583092
eave_m: 4.4
total_m: 6.6
quality_verdict: PASS
quality_mean: 3.5
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010917.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010917.pdf
---
# Hoogdal School (100010917)

NPS Text/Photos not digitized; substitute source used and labelled (see gaps). Overture 2026-12-16.0 footprint GERS `85c7a44c-fbb3-47b6-b945-cd1199fc850f`; sculpt origin = footprint
ring vertex-mean anchor [-122.258436, 48.5583092]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
NPS not digitized. Substitute DAHP: 1916 1-story Craftsman 1350sqft concrete weatherboard asphalt brick. Bell inferred.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.0, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.5, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Substitute fenestration inferred
- Outhouses omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
