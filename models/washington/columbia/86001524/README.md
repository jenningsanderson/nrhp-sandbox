---
nrhp_ref: '86001524'
name: "Weinhard, Jacob, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "NW of Dayton"
gers_id: dea0a14c-863e-4d0e-bf64-39ac5dfa3492
status: finished
publishable: true
held_reason: null
lon: -117.9971992
lat: 46.3211518
eave_m: 6.0
total_m: 9.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001524.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001524.pdf
---
# Weinhard, Jacob, House (86001524)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `dea0a14c-863e-4d0e-bf64-39ac5dfa3492`; sculpt origin = footprint
ring vertex-mean anchor [-117.9971992, 46.3211518]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: late Queen Anne broad gables returns shingle upper full porch round columns recessed balcony modillions. Photo shingled gable wraparound porch balcony dormers.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Balcony simplified
- Rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
