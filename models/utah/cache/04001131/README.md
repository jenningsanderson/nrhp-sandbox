---
nrhp_ref: 1049177
name: Webb, S. Milton and Alba C., House
state: utah
county: cache
city: Richmond
address: 143 S. State St.
gers_id: 30cda6ee-4b84-4642-85c0-70178a279544
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8083874375
lat: 41.919656350000004
eave_height_m: 5.6
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001131.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001131.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001131
anchor:
  lon: -111.8083874375
  lat: 41.919656350000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000591eff60bbf35bc0f519ab28b9f54440eceb0ac7bdf35bc06c92c437b9f544409f09a8cbbdf35bc09617aaacb7f544401c148376bdf35bc0d8d825aab7f544408d70a47dbdf35bc0f711ae36b5f54440f38304d6bbf35bc0fd169d2cb5f54440aca690d0bbf35bc0905a7226b7f544406b5bde66bbf35bc0d21bee23b7f54440591eff60bbf35bc0f519ab28b9f54440
  bbox:
  - -111.8084592
  - 41.9195915
  - -111.8083117
  - 41.9197149
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001131 — Webb, S. Milton and Alba C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1936 1.5-story International Style residence, asymmetrical roughly rectangular footprint angled projection + porch cutout south elevation, original flat roof later pitched behind new parapet, raised basement, asbestos-cement shingle siding horizontal lines, west facade main entrance south, concrete entrance porch wraps SW corner metal railing, large corner windows NW + NE, horizontal colour bands, attached garage c.1950 north. Photos p.1 viewed (west facade, garage left/north).

## Match decision

Reassigned to candidate 1 (score 32.5, dist 7.5 m) over top candidate 0 (33.3, plain 13x7.7 m rectangle east): address geocode at candidate 1 centre, L-shaped trace with south projection + north garage convergence. Identity held.
Anchor = footprint ring vertex-mean (-111.8083874375, 41.919656350000004),
never the NRHP point [-111.80826276799996, 41.919605459000024]. Footprint 135.7 m2,
dist 7.5 m, score 32.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.6 m, total 6.3 m. 1.5-story over raised basement; parapet 6.3 from photo; Overture h 3.92 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Angled SW projection with angled window and metal-railed porch cutout, raised basement in accent band with basement windows, NW/NE corner windows, wider horizontal colour bands, north garage with large door and coping.

Could not fix: Identity still held (reassigned candidate); cache does not prove identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [12.0, 6.9, 15.0] m, ymax 6.9 m,
1529 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001131 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (west facade) + Section 7; identity-held. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held (reassigned candidate); attached north garage and SW wrap entrance porch with metal railing weak, corner windows oversized on rear azimuth, horizontal colour bands token.
footprintProblem: unsure-match
Fix instructions: Confirm identity first; then angled south projection/porch cutout, raised basement, corner windows NW+NE, colour bands, north garage.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 540 -> stage2 968 -> stage3 1172 (monotonic detail add, no stage-4 geometry change by judge). Bbox [11.8, 6.9, 15.0] m (x/y/z), ymax 6.9 m. Palette wall/roof/trim/accent = [[0.82, 0.8, 0.74], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held (reassigned candidate); corner windows remain oversized and the angled SW porch/railing is weak.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1172 -> stage5 1529; bbox [12.0, 6.9, 15.0] m (x/y/z), ymax 6.9 m; palette [[0.82, 0.8, 0.74], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Flat roof behind parapet, horizontal bands, raised basement and north garage read, but identity is unproven.
