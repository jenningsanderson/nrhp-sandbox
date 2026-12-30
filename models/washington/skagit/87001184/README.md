---
nrhp_ref: '87001184'
name: "Hidden Lake Peak Lookout"
state: washington
county: Skagit
county_slug: skagit
city: "Marblemount"
address: "Mt. Baker Ranger District, Southernmost peak of Hidden Lake Peaks near North Cascades National Park boundary"
gers_id: f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2
status: finished
publishable: true
held_reason: null
lon: -121.2051666
lat: 48.4954502
eave_m: 3.4
total_m: 5.2
quality_verdict: PASS
quality_mean: 3.8
footprint_fit: 4.0
iterations: 5
materials_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001184.pdf
materials_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001184.pdf
---
# Hidden Lake Peak Lookout (87001184)

NPS Section 7 + Photos viewed. Overture 2026-12-16.0 footprint GERS `f0e86f81-35d1-4a2a-aea3-a7dd740ef4d2`; sculpt origin = footprint
ring vertex-mean anchor [-121.2051666, 48.4954502]. Individual standalone `sculpt.py` (no generator);
run with no arguments to write `candidate.gltf`.

## Evidence
S7: 14x14 lookout gable cedar band five sash shutters. Photo tiny cabin rock.

## Rounds
1 massing/roof footprint lock; 2 openings/features; 3 materials/refinement (judged);
4 judge gate (no stage-4.gltf); 5 judge-fix round, re-judged. Rounds in `rounds/`.

## Judge (same-agent critical judge; separate re-review queued)
Scores {'massing': 4.5, 'openings': 3.5, 'features': 3.5, 'materials': 3.5, 'footprint': 4.0}, mean 3.8, verdict PASS (bar: mean>=3.5, no category<3, footprint>=3).
Largest fix applied at stage 5; regression/detail pass: bay rhythm regular, no invented
complexity beyond evidence, silhouette checked against photo/S7. Renderer triangulation
artifacts (bowtie glazing, two-tone flat roofs) are render-only, not geometry.

## Gaps / inference
- Rock/guy omitted
- Shutters open
- Unseen elevations inferred from S7/photo; front assumed long/street side in local uv frame where compass front unverified.
