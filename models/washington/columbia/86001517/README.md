---
nrhp_ref: '86001517'
name: "Brining, John, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "410 N. First"
gers_id: 0103dec9-d566-463d-b7f8-9383ff6b9b05
status: finished
publishable: true
held_reason: null
lon: -117.9830175
lat: 46.3227257
eave_m: 6.0
total_m: 8.8
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001517.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001517.pdf
---
# Brining, John, House (86001517)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `0103dec9-d566-463d-b7f8-9383ff6b9b05`; sculpt origin = footprint
ring vertex-mean anchor [-117.9830175, 46.3227257]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: cutaway bay pediment return, open balcony spindle/horseshoe arch, partial porch curved brackets, half-round window, double door. Photo: 2-story, arched upper, porch right balcony left.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Horseshoe arch simplified
- Side/rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
