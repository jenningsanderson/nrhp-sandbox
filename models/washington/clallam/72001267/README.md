---
nrhp_ref: '72001267'
name: "Tatoosh Island"
state: washington
county: Clallam
county_slug: clallam
city: "Olympic Peninsula"
address: "NW of Cape Flattery"
gers_id: 7b5d9832-99a5-43e1-8e38-0f2319f84cfa
status: held
publishable: false
held_reason: "judge 3.4 footprint 3.0: Distant photo keeper inferred; Other buildings omitted"
lon: -124.7356273
lat: 48.3915362
eave_m: 6.0
total_m: 21.5
quality_verdict: HELD
quality_mean: 3.4
footprint_fit: 3.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001267.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001267.pdf
---
# Tatoosh Island (72001267)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `7b5d9832-99a5-43e1-8e38-0f2319f84cfa`; sculpt origin = footprint
ring vertex-mean anchor [-124.7356273, 48.3915362]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: white conical 64ft grey stone Fresnel. Photo distant island. Keeper footprint tower center.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}, mean 3.4, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Distant photo keeper inferred
- Other buildings omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
