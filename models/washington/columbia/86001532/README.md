---
nrhp_ref: '86001532'
name: "Thronson, J. A., House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "510 S. Fourth"
gers_id: 1c8bc309-f5da-4453-a7bb-0c24dffc4bc6
status: finished
publishable: true
held_reason: null
lon: -117.9731397
lat: 46.3179748
eave_m: 6.2
total_m: 9.4
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001532.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001532.pdf
---
# Thronson, J. A., House (86001532)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `1c8bc309-f5da-4453-a7bb-0c24dffc4bc6`; sculpt origin = footprint
ring vertex-mean anchor [-117.9731397, 46.3179748]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: all-brick square steep gable-on-hip, 2-story pedimented pavilion two facades horseshoe arches, dentil belt, dormer. Photo brick cube pavilion arch steep roof.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Glass pediment simplified
- Horseshoe approx
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
