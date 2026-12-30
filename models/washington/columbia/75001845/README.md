---
nrhp_ref: '75001845'
name: "Columbia County Courthouse"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "341 E. Main"
gers_id: c9a59524-9f39-4d18-8d32-cd9f4533b2cb
status: finished
publishable: true
held_reason: null
lon: -117.9786553
lat: 46.3211995
eave_m: 9.2
total_m: 11.8
quality_verdict: PASS
quality_mean: 3.9
footprint_fit: 4.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001845.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001845.pdf
---
# Columbia County Courthouse (75001845)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `c9a59524-9f39-4d18-8d32-cd9f4533b2cb`; sculpt origin = footprint
ring vertex-mean anchor [-117.9786553, 46.3211995]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 1886 2-story+basement brick/cement, abbreviated cruciform wings, 12ft stairs, portico/balcony, quoins/pilasters, pediment sunburst, 3 segmental-arch openings/elevation. Photo: white courthouse portico/stair hip cresting.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}, mean 3.9, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Sunburst/quoins simplified
- Rear portico from S7
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
