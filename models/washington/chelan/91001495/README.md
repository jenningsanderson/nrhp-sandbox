---
nrhp_ref: '91001495'
name: "Ruby Theater"
state: washington
county: Chelan
county_slug: chelan
city: "Chelan"
address: "135 E. Woodin Ave."
gers_id: 23c3446b-c9db-47d4-87ce-6f89096a818d
status: held
publishable: false
held_reason: "judge 3.4 footprint 3.5: Clipped approx"
lon: -120.0174259
lat: 47.8402041
eave_m: 5.4
total_m: 8.8
quality_verdict: HELD
quality_mean: 3.4
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001495.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001495.pdf
---
# Ruby Theater (91001495)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `23c3446b-c9db-47d4-87ce-6f89096a818d`; sculpt origin = footprint
ring vertex-mean anchor [-120.0174259, 47.8402041]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1.5 steep gable clipped drop porch dormer. Photo steep porch dormer.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.4, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Clipped approx
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
