---
nrhp_ref: '73001865'
name: "Wells House"
state: washington
county: Chelan
county_slug: chelan
city: "Wenatchee"
address: "1300 5th St."
gers_id: 917b152d-40e3-4d0b-b190-eff1c7509eaf
status: held
publishable: false
held_reason: "judge 3.4 footprint 3.0: Merged core; Rock texture"
lon: -120.3336087
lat: 47.431323
eave_m: 7.0
total_m: 9.4
quality_verdict: HELD
quality_mean: 3.4
footprint_fit: 3.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001865.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001865.pdf
---
# Wells House (73001865)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `917b152d-40e3-4d0b-b190-eff1c7509eaf`; sculpt origin = footprint
ring vertex-mean anchor [-120.3336087, 47.431323]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 2 rock rounded tower hip porch rock piers. Photo rock tower hip porch. Footprint merged L; core.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 3.0}, mean 3.4, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Merged core
- Rock texture
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
