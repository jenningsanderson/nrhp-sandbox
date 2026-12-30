---
nrhp_ref: '07000736'
name: "Dodger Point Fire Lookout"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "Approx. 13 mi. along Dodger Point Trail starting at the Whiskey Bend Trail"
gers_id: 4ea0e0b2-17ed-4b95-8363-de75cd646114
status: finished
publishable: true
held_reason: null
lon: -123.5098394
lat: 47.8740655
eave_m: 3.3
total_m: 5.1
quality_verdict: PASS
quality_mean: 3.9
footprint_fit: 4.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000736.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000736.pdf
---
# Dodger Point Fire Lookout (07000736)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `4ea0e0b2-17ed-4b95-8363-de75cd646114`; sculpt origin = footprint
ring vertex-mean anchor [-123.5098394, 47.8740655]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 15sq clapboard shake gable stone 5win/elev NW door shutters. Photo white cabin shutter stone.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}, mean 3.9, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Shutters band
- Interior omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
