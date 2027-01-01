---
nrhp_ref: 100001077
name: River Heights Sinclair Station
state: utah
county: cache
city: River Heights
address: 594 South 400 East
gers_id: 3c31cce3-a901-4ea8-97b1-1d72c9822b01
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.82557344
lat: 41.7216267
eave_height_m: 5.0
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001077
anchor:
  lon: -111.82557344
  lat: 41.7216267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000ab4d524fd5f45bc02a87bb1f5cdc44402ea23726d5f45bc09f91088d60dc444068cbb914d7f45bc0f2bd75b460dc4440cd1dfd2fd7f45bc0ca784abd5ddc4440bcb5a73fd6f45bc089bd06335cdc4440ab4d524fd5f45bc02a87bb1f5cdc4440
  bbox:
  - -111.825634
  - 41.7215614
  - -111.8255096
  - 41.7217012
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001077 — River Heights Sinclair Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

1950 one-story service-bay station footprint approx 32.5x25.5 ft angled cut 17.5 ft at southwest corner, concrete block walls brick facing south/southwest facade painted white Modern, parapet three elevations flat built-up roof slopes north, walls over 16 ft seamed metal coping, two service bays west garage doors glass/wood panels, plate-glass windows south + angled facade green trim, front door centre angled section, Sinclair signage restored (lettering not modelled). Photos PDF undigitized; text only. Trace longer N-S; building modelled in north portion.

## Match decision

Score 39.3, dist 0.7 m, margin 15.9; accepted.
Anchor = footprint ring vertex-mean (-111.82557344, 41.7216267),
never the NRHP point [-111.82557678199998, 41.72155761700003]. Footprint 134.2 m2,
dist 0.7 m, score 39.3, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.0 m, total 5.5 m. Walls over 16 ft; parapet 5.5 from text; no Overture height. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Shrunk to documented 25.5x32.5ft in north trace with true angled SW cut (prism polygon, ~17.5ft diagonal, 13ft south elevation), plate glass on south+angled facades, centre door on angled section, two west service-bay doors, parapet/flat roof following polygon, green accent trim band.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [8.3, 5.5, 10.5] m, ymax 5.5 m,
507 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 100001077 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; dimensions explicit in Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Model bbox 9.2x11.9 m near-square vs documented 32.5x25.5 ft (9.9x7.8 m) with 17.5 ft angled SW cut; angled facade/plate glass not readable, trace length retained.
footprintProblem: too-big
Fix instructions: Shrink to documented footprint in north trace, cut SW corner at angle with centre door, two west service bays with glass/wood doors, parapet/flat roof, green trim.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 216 -> stage2 440 -> stage3 556 (monotonic detail add, no stage-4 geometry change by judge). Bbox [9.2, 5.5, 11.9] m (x/y/z), ymax 5.5 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.16, 0.3, 0.24]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Photos PDF undigitized and trace is too big (building modelled in north portion); green plate glass is over-saturated.
footprintProblem: too-big
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 556 -> stage5 507; bbox [8.3, 5.5, 10.5] m (x/y/z), ymax 5.5 m; palette [[0.88, 0.86, 0.8], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.16, 0.3, 0.24]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Tri count fell from the angled-prism simplification; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Angled SW cut, south/angled plate glass, centre door, two west service bays and parapet now match documented 32.5x25.5 ft form, but undigitized stays HELD.
