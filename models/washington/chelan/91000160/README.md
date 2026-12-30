---
nrhp_ref: '91000160'
name: "Lucerne Guard Station"
state: washington
county: Chelan
county_slug: chelan
city: "Lucerne"
address: "S shore of Lake Chelan, Wenatchee NF"
gers_id: eda45cc5-afaf-4b12-a28f-480d3ed69f4e
status: finished
publishable: true
held_reason: null
lon: -120.5903339
lat: 48.202117
eave_m: 7.4
total_m: 10.2
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000160.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000160.pdf
---
# Lucerne Guard Station (91000160)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `eda45cc5-afaf-4b12-a28f-480d3ed69f4e`; sculpt origin = footprint
ring vertex-mean anchor [-120.5903339, 48.202117]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2 frame side gable double sash center porch 2 chimneys. Photo white school porch gable.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Wing inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
