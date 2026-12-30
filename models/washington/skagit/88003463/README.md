---
nrhp_ref: '88003463'
name: "Backus--Marblemount Ranger Station House No. 1010"
state: washington
county: Skagit
county_slug: skagit
city: "Marblemount"
address: "Ranger Station Rd., 1 mi. N of WA 20"
gers_id: ee5f21e3-2456-4629-bacf-4845bac70188
status: finished
publishable: true
held_reason: null
lon: -121.4492627
lat: 48.5409453
eave_m: 3.5
total_m: 5.8
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003463.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003463.pdf
---
# Backus--Marblemount Ranger Station House No. 1010 (88003463)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `ee5f21e3-2456-4629-bacf-4845bac70188`; sculpt origin = footprint
ring vertex-mean anchor [-121.4492627, 48.5409453]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 28x34 shed porch 3bay 1.5 cedar shingle shake gable center entry porticos dormer. Photo dark cabin center door.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Stickwork simplified
- N porch inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
