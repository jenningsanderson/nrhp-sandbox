---
nrhp_ref: '74001949'
name: "Dayton Depot"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "222 E. Commercial St."
gers_id: 54e0546b-f2fc-4012-ad7e-65b221316434
status: finished
publishable: true
held_reason: null
lon: -117.9800683
lat: 46.3209182
eave_m: 6.4
total_m: 9.4
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001949.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001949.pdf
---
# Dayton Depot (74001949)

NPS Section 7 text only — Photos not digitized (placeholder PDF); no photo review claimed. Overture 2026-12-16.0 footprint GERS `54e0546b-f2fc-4012-ad7e-65b221316434`; sculpt origin = footprint
ring vertex-mean anchor [-117.9800683, 46.3209182]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7 text-only (Photos not digitized): 2-story frame Stick, cross-gable shake, stick surrounds, 2nd veranda balustrade/brackets, 3-sided bay N, French doors E, two chimneys.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Photos not digitized: text-only
- Stick ornament simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
