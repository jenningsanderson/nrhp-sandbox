---
nrhp_ref: '100004790'
name: "Fraternal Order of Eagles Hall-Anacortes"
state: washington
county: Skagit
county_slug: skagit
city: "Anacortes"
address: "901 Seventh St."
gers_id: 66418501-2750-4dc5-b0b4-d1855d8dae14
status: finished
publishable: true
held_reason: null
lon: -122.611306
lat: 48.5164602
eave_m: 9.0
total_m: 10.4
quality_verdict: PASS
quality_mean: 3.9
footprint_fit: 4.5
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004790.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004790.pdf
---
# Fraternal Order of Eagles Hall-Anacortes (100004790)

NPS Section 7 text only — Photos not digitized (placeholder PDF); no photo review claimed. Overture 2026-12-16.0 footprint GERS `66418501-2750-4dc5-b0b4-d1855d8dae14`; sculpt origin = footprint
ring vertex-mean anchor [-122.611306, 48.5164602]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7 text-only Photos not digitized: 60x100 2-story basement ragged brick flat parapet modillion cornice arch entry fan paired windows.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.5}, mean 3.9, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Text-only
- Plywood windows glazed
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
