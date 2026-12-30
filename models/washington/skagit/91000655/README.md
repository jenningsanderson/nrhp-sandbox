---
nrhp_ref: '91000655'
name: "US Post Office--Sedro Woolley Main"
state: washington
county: Skagit
county_slug: skagit
city: "Sedro Woolley"
address: "111 Woodworth St."
gers_id: ade9a455-b4d1-43c0-823b-f822ff8e9b6f
status: finished
publishable: true
held_reason: null
lon: -122.2396154
lat: 48.5042685
eave_m: 5.6
total_m: 6.3
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000655.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000655.pdf
---
# US Post Office--Sedro Woolley Main (91000655)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `ade9a455-b4d1-43c0-823b-f822ff8e9b6f`; sculpt origin = footprint
ring vertex-mean anchor [-122.2396154, 48.5042685]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1 red brick raised basement Starved Classicism center entry 2 bays granite steps triple sash frieze coping. Photo low brick flat entry. Rear loading sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Eagle/lettering omitted
- Dock inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
