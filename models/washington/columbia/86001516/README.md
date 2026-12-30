---
nrhp_ref: '86001516'
name: "Bishop, A. H., House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "622 E. Richmond"
gers_id: a8df9cb3-344c-47bf-8f0d-aefdf67449d9
status: finished
publishable: true
held_reason: null
lon: -117.9765388
lat: 46.3257661
eave_m: 5.2
total_m: 8.6
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001516.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001516.pdf
---
# Bishop, A. H., House (86001516)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `a8df9cb3-344c-47bf-8f0d-aefdf67449d9`; sculpt origin = footprint
ring vertex-mean anchor [-117.9765388, 46.3257661]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: gables full returns, decorative shingle gable, shed dormer, shingled round turret, cutaway corner, partial porch spindle frieze/turned supports, 1/1 sash. Photo: turret cone left, steep gable, porch.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Turret windows simplified
- Rear porch inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
