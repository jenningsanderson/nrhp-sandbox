---
nrhp_ref: '78002739'
name: "Bank of Starbuck"
state: washington
county: Columbia
county_slug: columbia
city: "Starbuck"
address: "Main and McNeil Sts."
gers_id: 53723b24-3983-4b26-a91b-8ea8a2cbd251
status: finished
publishable: true
held_reason: null
lon: -118.127438
lat: 46.5194564
eave_m: 4.6
total_m: 5.4
quality_verdict: PASS
quality_mean: 3.9
footprint_fit: 4.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002739.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002739.pdf
---
# Bank of Starbuck (78002739)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `53723b24-3983-4b26-a91b-8ea8a2cbd251`; sculpt origin = footprint
ring vertex-mean anchor [-118.127438, 46.5194564]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1-story red brick rectangular, flat roof parapet, cast-stone entablature/cornice, corner pilasters, arched Main St entry + broad semicircular arched window, grey cast-stone trim. Photo p1: corner bank, big arch window, arched door, arched side windows.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}, mean 3.9, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Boarded arch glazing simplified
- Rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
