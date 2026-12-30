---
nrhp_ref: '77001357'
name: "Anacortes Public Library"
state: washington
county: Skagit
county_slug: skagit
city: "Anacortes"
address: "1305 8th St."
gers_id: c22802a2-3d67-4186-ac28-411a70fef855
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Merged footprint core only; Skylight/lettering omitted"
lon: -122.6177335
lat: 48.5153334
eave_m: 7.6
total_m: 8.6
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001357.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001357.pdf
---
# Anacortes Public Library (77001357)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `c22802a2-3d67-4186-ac28-411a70fef855`; sculpt origin = footprint
ring vertex-mean anchor [-122.6177335, 48.5153334]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Greek cross 2-story basement buff brick flat skylight portico Ionic entablature high parapet pilaster wings. Photo classical Carnegie arched entry steps. Footprint 1121m2 Westminster Presbyterian merged; library core E sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}, mean 3.2, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged footprint core only
- Skylight/lettering omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
