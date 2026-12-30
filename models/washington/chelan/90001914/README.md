---
nrhp_ref: '90001914'
name: "Sugarloaf Peak Lookout"
state: washington
county: Chelan
county_slug: chelan
city: "Leavenworth"
address: "Summit of Sugarloaf Peak"
gers_id: b64f2b91-93ee-48e6-bd93-f21dc45899b6
status: held
publishable: false
held_reason: "judge 3.4 footprint 3.5: Porch piers simplified"
lon: -120.5279901
lat: 47.7570077
eave_m: 5.0
total_m: 8.6
quality_verdict: HELD
quality_mean: 3.4
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001914.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001914.pdf
---
# Sugarloaf Peak Lookout (90001914)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `b64f2b91-93ee-48e6-bd93-f21dc45899b6`; sculpt origin = footprint
ring vertex-mean anchor [-120.5279901, 47.7570077]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Craftsman 1.5 gable porch dormer brick chimney. Photo steep porch chimney.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.4, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Porch piers simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
