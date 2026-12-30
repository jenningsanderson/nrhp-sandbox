---
nrhp_ref: '87001942'
name: "St. Andrew's Episcopal Church"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "206 S. Peabody St."
gers_id: 27e72adc-ee37-459c-8fc3-f5630ad05086
status: finished
publishable: true
held_reason: null
lon: -123.4296932
lat: 48.1158356
eave_m: 4.6
total_m: 9.2
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001942.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001942.pdf
---
# St. Andrew's Episcopal Church (87001942)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `27e72adc-ee37-459c-8fc3-f5630ad05086`; sculpt origin = footprint
ring vertex-mean anchor [-123.4296932, 48.1158356]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Gothic wood steep gable pointed stained buttresses shingle L chapel choir narthex paired. Photo dark shingle pointed gable wing. Arch approx pointed.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Buttresses omitted masses
- Stained plain
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
