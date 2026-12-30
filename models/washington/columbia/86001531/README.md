---
nrhp_ref: '86001531'
name: "Pietrzycki, Dr. Marcel, House"
state: washington
county: Columbia
county_slug: columbia
city: "Dayton"
address: "415 E. Clay"
gers_id: 198fdd5e-af59-43c4-8074-eb70d11acecd
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Merged footprint core only; Quoins simplified"
lon: -117.9765779
lat: 46.3207354
eave_m: 6.0
total_m: 9.2
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001531.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001531.pdf
---
# Pietrzycki, Dr. Marcel, House (86001531)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `198fdd5e-af59-43c4-8074-eb70d11acecd`; sculpt origin = footprint
ring vertex-mean anchor [-117.9765779, 46.3207354]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: clipped gable modillions quoins hood molds wall dormer front bay balustrade partial porch. Photo steep clipped gable bay porch. Footprint 314m2 merged; core sub-rect.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}, mean 3.2, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged footprint core only
- Quoins simplified
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
