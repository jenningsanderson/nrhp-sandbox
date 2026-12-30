---
nrhp_ref: '86001526'
name: "Kelley, Mancel, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "1301 S. Fifth"
gers_id: dc9366ea-dac3-426c-9303-b5e8c60fc89f
status: finished
publishable: true
held_reason: null
lon: -117.9623246
lat: 46.3099349
eave_m: 5.0
total_m: 8.2
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001526.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001526.pdf
---
# Kelley, Mancel, House (86001526)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `dc9366ea-dac3-426c-9303-b5e8c60fc89f`; sculpt origin = footprint
ring vertex-mean anchor [-117.9623246, 46.3099349]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: ell 1.5 end gable +1 side gable, decorative shingle, drop siding, central bay, partial porch. Photo gable front bay porch wing.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Shingle pattern texture
- Rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
