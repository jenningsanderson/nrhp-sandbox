---
nrhp_ref: '86001519'
name: "Dexter House No. 1"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "515 S. Fourth"
gers_id: 9215aa8c-1e76-49f1-a30a-5dc320de43da
status: finished
publishable: true
held_reason: null
lon: -117.9724705
lat: 46.318352
eave_m: 5.4
total_m: 9.0
quality_verdict: PASS
quality_mean: 3.6
footprint_fit: 3.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001519.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001519.pdf
---
# Dexter House No. 1 (86001519)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `9215aa8c-1e76-49f1-a30a-5dc320de43da`; sculpt origin = footprint
ring vertex-mean anchor [-117.9724705, 46.318352]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Downingesque steep cross gables, Gothic windows brick labels, porch flattened Gothic arches, bay 3 flat-arch, Dexter brick addition. Photo: dark brick twin front gables porch.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.5}, mean 3.6, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Addition junction approximate
- Rear inferred
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
