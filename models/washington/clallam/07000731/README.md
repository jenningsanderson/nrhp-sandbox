---
nrhp_ref: '07000731'
name: "Humes Ranch Cabin (Boundary Increase)"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "2.5 mi. from the Whiskey Bend Trailhead"
gers_id: 610d79fd-23cd-40b5-a925-7e9350ad5c22
status: finished
publishable: true
held_reason: null
lon: -123.5467116
lat: 47.9495978
eave_m: 2.9
total_m: 4.9
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000731.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000731.pdf
---
# Humes Ranch Cabin (Boundary Increase) (07000731)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `610d79fd-23cd-40b5-a925-7e9350ad5c22`; sculpt origin = footprint
ring vertex-mean anchor [-123.5467116, 47.9495978]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 15x18 log stone intersecting gables hip porch addition. Photo long log shake porch.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Log texture
- Junction approx
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
