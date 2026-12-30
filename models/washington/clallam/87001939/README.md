---
nrhp_ref: '87001939'
name: "Paris, Joseph, House"
state: washington
county: Clallam
county_slug: clallam
city: "Port Angeles"
address: "101 E. Fifth St."
gers_id: 7735a84c-5481-4e21-9cae-88463958466c
status: finished
publishable: true
held_reason: null
lon: -123.4363151
lat: 48.115637
eave_m: 3.7
total_m: 7.6
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001939.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001939.pdf
---
# Paris, Joseph, House (87001939)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `7735a84c-5481-4e21-9cae-88463958466c`; sculpt origin = footprint
ring vertex-mean anchor [-123.4363151, 48.115637]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Craftsman airplane upper room ribbon 50x30 intersecting low gables cross porch tiered. Photo bungalow upper chimney.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Flared peaks approx
- Purlins simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
