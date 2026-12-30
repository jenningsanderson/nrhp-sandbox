---
nrhp_ref: '07000733'
name: "Michael's Cabin"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "Along Elwha River Trail; approx 2 mi. from Whiskey Bend Trailhead"
gers_id: c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4
status: finished
publishable: true
held_reason: null
lon: -123.5542518
lat: 47.9531427
eave_m: 3.0
total_m: 5.3
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000733.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000733.pdf
---
# Michael's Cabin (07000733)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `c1f4bd6f-fcc5-41e4-95f1-35b3dd9981d4`; sculpt origin = footprint
ring vertex-mean anchor [-123.5542518, 47.9531427]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: log saddle shake gable shed porch peeled logs rear porch centered door. Photo log steep shake porch.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Log texture
- Rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
