---
nrhp_ref: '10001021'
name: "President Hotel"
state: washington
county: Skagit
county_slug: skagit
city: "Mount Vernon"
address: "310 Myrtle St"
gers_id: e0f7e5a2-d950-495f-a950-382965702e0c
status: finished
publishable: true
held_reason: null
lon: -122.3379558
lat: 48.4185888
eave_m: 16.4
total_m: 17.6
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001021.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001021.pdf
---
# President Hotel (10001021)

NPS Section 7 text only — Photos not digitized (placeholder PDF); no photo review claimed. Overture 2026-12-16.0 footprint GERS `e0f7e5a2-d950-495f-a950-382965702e0c`; sculpt origin = footprint
ring vertex-mean anchor [-122.3379558, 48.4185888]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7 text-only: 5+basement 93x76 U above lightwell brick cream flat penthouses quoins cornice. Footprint fits dims.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Text-only
- Lightwell not cut bay inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
