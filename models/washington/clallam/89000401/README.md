---
nrhp_ref: '89000401'
name: "US Quarantine Station Surgeon's Residence"
state: washington
county: Clallam
county_slug: clallam
city: "Sequim"
address: "101 Discovery Way, Diamond Point"
gers_id: da0b6fbe-150a-4e0f-9620-aa9fff36ee69
status: held
publishable: false
held_reason: "judge 3.4 footprint 3.0: Merged core; Lattice simplified"
lon: -122.9208372
lat: 48.0942107
eave_m: 4.4
total_m: 8.2
quality_verdict: HELD
quality_mean: 3.4
footprint_fit: 3.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000401.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000401.pdf
---
# US Quarantine Station Surgeon's Residence (89000401)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `da0b6fbe-150a-4e0f-9620-aa9fff36ee69`; sculpt origin = footprint
ring vertex-mean anchor [-122.9208372, 48.0942107]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: square 40 piers lattice massive hip veranda 4 sides dormers chimneys paired. Photo hip veranda dormer chimney. Merged core.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}, mean 3.4, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged core
- Lattice simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
