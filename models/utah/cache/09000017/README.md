---
nrhp_ref: 09000017
name: Crockett House
state: utah
county: cache
city: Logan
address: 82 Crockett Ave.
gers_id: 75d137f0-0da3-4b48-9d86-bd671e931b79
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.812479125
lat: 41.73665825
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000017
anchor:
  lon: -111.812479125
  lat: 41.73665825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000606d31e4fdf35bc0bba6f6d84cde4440c426327301f45bc0026d61cc4cde44401d2a7c6c01f45bc0646d9dc948de444084d0e6ddfdf35bc01ca732d648de4440606d31e4fdf35bc0bba6f6d84cde4440
  bbox:
  - -111.8125885
  - 41.7365963
  - -111.8123698
  - 41.7367202
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000017 — Crockett House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

Gothic Revival/Eastlake yellow-brick house c.1887 1.5-story hall-parlor rectangular angled corners ridge parallel street, rock-faced red brick segmental arches + water table, symmetrical facade central entrance sidelights/transom, three gabled dormers centre facade semi-circular bargeboards pendants, scrolled brackets sunbursts angled corners, 1915 two-story brick rear addition east + frame sleeping porch, bungalow front porch battered columns. Photos PDF undigitized; text only.

## Match decision

Named candidate 'Crockett House', score 63.0, dist 2.0 m, margin 45.2; accepted.
Anchor = footprint ring vertex-mean (-111.812479125, 41.73665825),
never the NRHP point [-111.81245863099997, 41.73673744700005]. Footprint 244.1 m2,
dist 2.0 m, score 63.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Crockett House. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.2 m, total 8.8 m. 1.5-story front / 2-story rear; eave 5.2/ridge 8.8 inferred; Overture h 5.07. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Facade dormers given trim bargeboard frames with pendants, scrolled corner brackets with red discs at angled corners, red segmental arches and red water table over yellow brick, battered (tapered-stack) porch columns; angled corners and 1915 rear addition kept.

Could not fix: Photos undigitized; detail from text only.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [18.7, 9.7, 13.1] m, ymax 9.7 m,
1410 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 09000017 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; judged on detailed Section 7 text. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Undigitized: three facade dormers present but semi-circular bargeboards/pendants, scrolled sunburst brackets at angled corners and red-brick arches/water table (dark band) weak.
footprintProblem: none
Fix instructions: Add bargeboards/pendants to dormers/gable ends, corner brackets, red segmental arches/water table over yellow brick, battered-column porch; keep angled corners and 1915 rear addition.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 248 -> stage2 754 -> stage3 906 (monotonic detail add, no stage-4 geometry change by judge). Bbox [18.5, 9.7, 12.8] m (x/y/z), ymax 9.7 m. Palette wall/roof/trim/accent = [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Photos PDF undigitized: dormer bargeboards/pendants, sunburst brackets and red arches/water table cannot be photo-verified.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 906 -> stage5 1410; bbox [18.7, 9.7, 13.1] m (x/y/z), ymax 9.7 m; palette [[0.72, 0.58, 0.38], [0.5, 0.27, 0.2], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Three facade dormers, angled corners, yellow brick with red trim, battered porch columns and rear addition follow Section 7, but undigitized stays HELD.
