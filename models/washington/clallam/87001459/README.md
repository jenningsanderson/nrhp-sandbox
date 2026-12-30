---
nrhp_ref: '87001459'
name: "Clallam County Courthouse"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "319 Lincoln St."
gers_id: 11b21084-cbed-4ce7-a0b0-f3a26a1e01cb
status: held
publishable: false
held_reason: "judge 2.7 footprint 1.5: Complex core siting approx; Clock simplified"
lon: -123.4325335
lat: 48.1159548
eave_m: 10.6
total_m: 19.5
quality_verdict: HELD
quality_mean: 2.7
footprint_fit: 1.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001459.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001459.pdf
---
# Clallam County Courthouse (87001459)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `11b21084-cbed-4ce7-a0b0-f3a26a1e01cb`; sculpt origin = footprint
ring vertex-mean anchor [-123.4325335, 48.1159548]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 90x65 2+basement attic red brick clock cupola pavilion Ionic sash. Photo brick clock tower. Footprint 6637 complex; historic core sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 2.0, 'openings': 3.5, 'features': 3.0, 'materials': 3.5, 'footprint': 1.5}, mean 2.7, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Complex core siting approx
- Clock simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
