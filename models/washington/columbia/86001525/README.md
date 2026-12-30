---
nrhp_ref: '86001525'
name: "Israel, Grover J., House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "305 S. Sixth"
gers_id: 28eff408-580e-4c14-ac02-08fed0970f0c
status: finished
publishable: true
held_reason: null
lon: -117.9724
lat: 46.3209669
eave_m: 6.2
total_m: 9.6
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001525.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001525.pdf
---
# Israel, Grover J., House (86001525)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `28eff408-580e-4c14-ac02-08fed0970f0c`; sculpt origin = footprint
ring vertex-mean anchor [-117.9724, 46.3209669]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2.5-story shingle/clapboard flared steep hip front gable cutaway bay, gambrel dormers, wraparound porch. Photo hip dormer porch front gable.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Flared eave approximated
- Diamond sash simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
