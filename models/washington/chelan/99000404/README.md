---
nrhp_ref: '99000404'
name: "Lord, Richard Hinton, House"
state: washington
county: Chelan
county_slug: chelan
city: "Chelan"
address: "121 E. Highland Ave."
gers_id: 63198117-35e8-4f38-918a-c9352fa6bd91
status: finished
publishable: true
held_reason: null
lon: -120.0175652
lat: 47.8459055
eave_m: 3.3
total_m: 6.0
quality_verdict: PASS
quality_mean: 3.5
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000404.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000404.pdf
---
# Lord, Richard Hinton, House (99000404)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `63198117-35e8-4f38-918a-c9352fa6bd91`; sculpt origin = footprint
ring vertex-mean anchor [-120.0175652, 47.8459055]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1.5 drop center porch log dormers stone end chimney center door. Photo stone chimney porch rustic.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.5, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Dormers simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
