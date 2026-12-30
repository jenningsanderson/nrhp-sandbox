---
nrhp_ref: '86001520'
name: "Dexter House No. 2"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "507 N. Third"
gers_id: f7c4c4aa-cb69-4002-99fd-c50916f881df
status: finished
publishable: true
held_reason: null
lon: -117.9811093
lat: 46.3242879
eave_m: 5.6
total_m: 8.6
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001520.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001520.pdf
---
# Dexter House No. 2 (86001520)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `f7c4c4aa-cb69-4002-99fd-c50916f881df`; sculpt origin = footprint
ring vertex-mean anchor [-117.9811093, 46.3242879]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: intersecting gambrels compound arch hoods brick, bay triple rounded, gothic transom front gambrel, ornate ridge chimney. Photo gambrel front bay porch. Mansard approx gambrel.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Gambrel approximated mansard
- Porch rail simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
