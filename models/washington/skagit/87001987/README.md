---
nrhp_ref: '87001987'
name: "Lincoln Theater and Commercial Block"
state: washington
county: Skagit
county_slug: skagit
city: "Mt. Vernon"
address: "301--329 Kincaid St. & 710--740 First St."
gers_id: cebb2602-1fc3-4a72-9229-ddb936894291
status: finished
publishable: true
held_reason: null
lon: -122.3382332
lat: 48.4176791
eave_m: 5.2
total_m: 12.6
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001987.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001987.pdf
---
# Lincoln Theater and Commercial Block (87001987)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `cebb2602-1fc3-4a72-9229-ddb936894291`; sculpt origin = footprint
ring vertex-mean anchor [-122.3382332, 48.4176791]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2.5 Mediterranean theater +1 storefronts brick terra-cotta 3panel arch casements crenelated parapet storefront piers. Photo theater storefront curve. Merged block two masses.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Marquee simplified
- Basketweave simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
