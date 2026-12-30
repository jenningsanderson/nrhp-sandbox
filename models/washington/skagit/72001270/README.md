---
nrhp_ref: '72001270'
name: "W. T. PRESTON (snagboat)"
state: washington
county: Skagit
county_slug: skagit
city: "Anacortes"
address: "Anacortes waterfront, R Ave., at foot of 7th St."
gers_id: 8524de9c-3fcc-436f-a5dc-22bfd2f6b1de
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Hull/boom simplified; Not building"
lon: -122.6091591
lat: 48.5161373
eave_m: 5.2
total_m: 17.4
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001270.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001270.pdf
---
# W. T. PRESTON (snagboat) (72001270)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `8524de9c-3fcc-436f-a5dc-22bfd2f6b1de`; sculpt origin = footprint
ring vertex-mean anchor [-122.6091591, 48.5161373]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: steel sternwheel snagboat 163.6x34.8 17ft wheel boom 57ft. Photo white decks crane stack. Vessel structure.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}, mean 3.2, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Hull/boom simplified
- Not building
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
