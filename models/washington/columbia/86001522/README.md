---
nrhp_ref: '86001522'
name: "Flintner, Frank, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "214 S. Sixth"
gers_id: c0b69cf0-686f-4b13-8dbd-e25441353190
status: finished
publishable: true
held_reason: null
lon: -117.9734239
lat: 46.3211175
eave_m: 4.8
total_m: 8.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001522.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001522.pdf
---
# Flintner, Frank, House (86001522)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `c0b69cf0-686f-4b13-8dbd-e25441353190`; sculpt origin = footprint
ring vertex-mean anchor [-117.9734239, 46.3211175]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: massive 1.5-story side gable, two end gable dormers, shingle/vergeboards, centered recessed porch, elliptical windows, balcony. Photo broad gable dormer inset porch. Exact address, point 63m.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Balcony/lattice simplified
- Front assumed long side
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
