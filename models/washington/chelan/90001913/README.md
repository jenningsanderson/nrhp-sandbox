---
nrhp_ref: '90001913'
name: "Tyee Mountain Lookout"
state: washington
county: Chelan
county_slug: chelan
city: "Entait"
address: "Summit of Tyee Mountain"
gers_id: ada99daa-e9ae-4092-8c49-d75f7b07f346
status: finished
publishable: true
held_reason: null
lon: -120.4714395
lat: 47.8642263
eave_m: 5.2
total_m: 8.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001913.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001913.pdf
---
# Tyee Mountain Lookout (90001913)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `ada99daa-e9ae-4092-8c49-d75f7b07f346`; sculpt origin = footprint
ring vertex-mean anchor [-120.4714395, 47.8642263]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1.5 gable partial porch dormer. Photo steep porch dormer.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Details simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
