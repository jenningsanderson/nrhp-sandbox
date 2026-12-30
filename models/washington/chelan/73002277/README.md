---
nrhp_ref: '73002277'
name: "Burbank Homestead Waterwheel"
state: washington
county: Chelan
county_slug: chelan
city: "Cashmere"
address: "600 Cotlets Way"
gers_id: d0e0c808-65d5-462b-8b8d-49c48f91379f
status: held
publishable: false
held_reason: "judge 2.7 footprint 1.5: Merged museum footprint; Disc approximates buckets"
lon: -120.4566164
lat: 47.5203198
eave_m: 8.5
total_m: 8.5
quality_verdict: HELD
quality_mean: 2.7
footprint_fit: 1.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73002277.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73002277.pdf
---
# Burbank Homestead Waterwheel (73002277)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `d0e0c808-65d5-462b-8b8d-49c48f91379f`; sculpt origin = footprint
ring vertex-mean anchor [-120.4566164, 47.5203198]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: wood wheel 26ft diameter moved museum grounds. Photo wheel flume. Footprint museum complex; wheel center. Structure.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}, mean 2.7, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged museum footprint
- Disc approximates buckets
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
