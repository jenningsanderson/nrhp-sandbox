---
nrhp_ref: '04001369'
name: "Wilson Hotel"
state: washington
county: Skagit
county_slug: skagit
city: "Anacortes"
address: "804 Commercial Ave."
gers_id: e72b0154-f23a-4a54-844a-883ac25d73ff
status: finished
publishable: true
held_reason: null
lon: -122.6130304
lat: 48.5156089
eave_m: 11.2
total_m: 12.4
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001369.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001369.pdf
---
# Wilson Hotel (04001369)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `e72b0154-f23a-4a54-844a-883ac25d73ff`; sculpt origin = footprint
ring vertex-mean anchor [-122.6130304, 48.5156089]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 3 Romanesque L painted brick mural S E 5bay arch entry repeated. Photo streetscape brick hotel. Overture h rejected.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Mural simplified
- Bay inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
