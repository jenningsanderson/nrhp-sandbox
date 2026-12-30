---
nrhp_ref: '86000840'
name: "Leavenworth Ranger Station"
state: washington
county: Chelan
county_slug: chelan
city: "Leavenworth"
address: "Wenatchee National Forest"
gers_id: 6f2a2439-2a18-4173-a65d-bd6c18a755bc
status: held
publishable: false
held_reason: "judge 3.2 footprint 2.5: Complex core residence omitted"
lon: -120.6575915
lat: 47.5987537
eave_m: 3.6
total_m: 5.6
quality_verdict: HELD
quality_mean: 3.2
footprint_fit: 2.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000840.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000840.pdf
---
# Leavenworth Ranger Station (86000840)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `6f2a2439-2a18-4173-a65d-bd6c18a755bc`; sculpt origin = footprint
ring vertex-mean anchor [-120.6575915, 47.5987537]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: Office 2084 1-story gable shake exposed eaves porch. Photo white office porch. Footprint complex point 69m; office core.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 3.0, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 2.5}, mean 3.2, verdict HELD (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Complex core residence omitted
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
