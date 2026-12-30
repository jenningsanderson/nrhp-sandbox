---
nrhp_ref: '91000539'
name: "Sekiu School"
state: washington
county: Clallam
county_slug: clallam
city: "Sekiu"
address: "Rice St."
gers_id: a8fd4cbd-9b43-472b-ad0d-71651a1389a9
status: finished
publishable: true
held_reason: null
lon: -124.3020862
lat: 48.2630596
eave_m: 4.3
total_m: 7.0
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000539.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000539.pdf
---
# Sekiu School (91000539)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `a8fd4cbd-9b43-472b-ad0d-71651a1389a9`; sculpt origin = footprint
ring vertex-mean anchor [-124.3020862, 48.2630596]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Craftsman cruciform front bay wings raised basement clapboard cross-gable casements porch truss. Photo porch stair gable wings.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Truss simplified
- Basement inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
