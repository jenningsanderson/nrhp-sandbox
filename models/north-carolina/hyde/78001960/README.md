---
nrhp_ref: '78001960'
name: Inkwell
state: north-carolina
county: hyde
city: Lake Landing
address: E of Lake Landing on U.S. 264
gers_id: 282c759e-5997-454e-b7af-bf26aeff39e0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held shape-convergence octagon score 17.4<34
lon: -76.0527081375
lat: 35.48463415
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001960
sculpt: sculpt.py
anchor:
  lon: -76.0527081375
  lat: 35.48463415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d6ad9e935e0353c0dda85f330abe4140998c1997600353c090f7aa9509be41405281936d600353c0d2ec702a08be41408db04dcf600353c079bb140d08be41407529649d600353c0e5d3635b06be41409ac3ff675e0353c0a9fd310807be4140f3226ea95e0353c019236d3e09be4140051b32795e0353c0fbdbaf4c09be4140d6ad9e935e0353c0dda85f330abe4140
  bbox:
  - -76.0527838
  - 35.484569
  - -76.0526371
  - 35.4846863
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; identity_held shape-convergence octagon score 17.4<34
  sculptor_agent: 133097a7-0288-4fa5-a26a-ad4dbf7b8fd7 ncF
  judge_agent: b574e50a-6aa2-4739-944a-6d04b67ccd6c J4 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001960 — Inkwell

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1855-57 Inkwell/Octagon House: eight-sided two-story frame house on brick piers, low-pitched tent roof rising all sides to central octagonal stuccoed-brick chimney, stuccoed exterior after restoration (weatherboard/shingle earlier), front entrance NW face, rear door SW, 6/6 sash centered N/E/S faces both levels + above entrance, bracketed cornice/frieze with dentils. NPS PDFs placeholders; NC HPO nomination extract (HY0002) read, no photos viewed.

## Match decision

Chosen GERS `282c759e-5997-454e-b7af-bf26aeff39e0` v4. identity_held shape-convergence: score 17.4, dist 22.6m, area 126.6m2, but candidate outline is 8-vertex ~13x13m octagon - only octagon house, south of US264 NRHP point; no other candidate within 63m. Sculpted flagged, score below threshold.
Anchor = footprint ring vertex-mean (-76.0527081375, 35.48463415), never the NRHP point [-76.05268709199999, 35.48488695700007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5x10.7 m frame (u at 10.6 deg), roof/massing per evidence.
2. Openings/features: bay rhythm, doors/windows per evidence; unseen elevations follow documented rhythm.
3. Refinement: porch/tower/cupola/chimneys/cornice as documented; ornament simplified.

Eave 6.2m two stories on piers, tent roof apex 8.8m, chimney ~9.7m inferred; Overture height 5.09m near eave. Gaps/inference flagged above. Mapillary not used.

## Judge reviews

# Independent judge review — hyde/78001960

Judge: NC independent judge J4 (did not sculpt this model). Local only; no GitHub.
Method: read SKILL.md judge loop and NC BRIEF judge section, README.md and sculpt.py, rendered candidate.gltf and rounds/stage-1.gltf with pipeline/render_gltf_png.py, and compared against the evidence stated in the README (real NPS text+photos only for hyde/77000110, viewed in cache-ncF; others text-only/substitute extracts, no nomination photos). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/2.5/3/3/3 = 3.10
Verdict: HELD
Largest discrepancy: Octagonal massing and tent roof are right, but windows/doors are protruding axis-aligned dark blocks detached from the angled faces, and the documented sash above the NW entrance is missing.
footprintProblem: unsure-match

## Critique

Evidence: NPS PDFs placeholders; NC HPO nomination extract only, no photos. Eight-sided two-story prism, low tent roof to central octagonal chimney, bracketed cornice band, brick-pier indication, NW entrance/SW rear door and N/E/S windows both levels follow the text. However opening blocks float/protrude in render, piers are dark accent rather than brick, cornice is a smooth cylinder band without brackets/dentils, and stucco palette is plausible only for restored state. Footprint shape convergence is compelling (only octagon, no candidate within 63 m) but score 17.4 at 22.6 m keeps identity held; model plan is smaller than the 126.6 m2 footprint.

## Regression and detail check

Regression/detail: stage-1 octagon/tent roof retained and remains the best element; stage-2/3 opening blocks introduce the main visual regression risk because they do not sit in the faces. Window positions are regular by face, central chimney silhouette is correct, no dormers/signage invented.

Independence: J4 did not sculpt this building and made no sculpt.py edits; this JUDGE.md is the only file written for this ref.
