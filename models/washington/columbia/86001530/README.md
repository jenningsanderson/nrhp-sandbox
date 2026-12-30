---
nrhp_ref: '86001530'
name: "Nilsson, Andrew, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "312 E. Patit"
gers_id: 5e233f19-c6c3-41f6-8e06-ba902f706155
status: finished
publishable: true
held_reason: null
lon: -117.9804279
lat: 46.3228742
eave_m: 6.4
total_m: 8.4
quality_verdict: PASS
quality_mean: 3.9
footprint_fit: 4.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001530.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001530.pdf
---
# Nilsson, Andrew, House (86001530)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `5e233f19-c6c3-41f6-8e06-ba902f706155`; sculpt origin = footprint
ring vertex-mean anchor [-117.9804279, 46.3228742]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2-story Italianate square shallow hip centered pediment, 2-story cutaway bay, partial porch, tall 1/1. Photo white Italianate porch bay pediment.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}, mean 3.9, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Scrollwork simplified
- Bay corners squared
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
