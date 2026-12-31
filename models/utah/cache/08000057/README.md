---
nrhp_ref: 08000057
name: Barrett, William & Elizabeth, Farmstead
state: utah
county: cache
city: Mendon
address: 20 S. 100 West
gers_id: 64c31682-6289-4897-997a-88d7d9fa4a18
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9789301
lat: 41.7075729
eave_height_m: 4.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000057
anchor:
  lon: -111.9789301
  lat: 41.7075729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b742588da5fe5bc0c68c4bb093da4440fd2d01f8a7fe5bc04f4244c593da44403f068607a8fe5bc0697c15cf8fda4440f91add9ca5fe5bc0e0c61cba8fda4440b742588da5fe5bc0c68c4bb093da4440
  bbox:
  - -111.9790057
  - 41.7075112
  - -111.9788545
  - 41.7076346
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

# 08000057 — Barrett, William & Elizabeth, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

1905 1.5-story Victorian Eclectic frame central-block-with-projecting-bays house, ship-lap siding white/aqua trim, two primary elevations north+west entrance angled NW corner, wrapping circular porch five Tuscan columns + two square posts concrete deck, north bay tripartite window, west octagonal bay, seven gables fish-scale shingles cornice returns scrolled brackets, three brick chimneys, one-story rear extension shed+gable. Photos PDF undigitized; text only, form inferred.

## Match decision

Nearest candidate 17.5 m, score 22.5 (<34), margin 22.5; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Anchor = footprint ring vertex-mean (-111.9789301, 41.7075729),
never the NRHP point [-111.97916427799998, 41.707515794000074]. Footprint 163.9 m2,
dist 17.5 m, score 22.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.7 m, total 8.4 m. 1.5-story; eave 4.7/ridge 8.4 inferred from type/text; Overture h 4.97. Photos PDF undigitized (PNG placeholder).
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Circular wrap porch given five Tuscan columns around arc plus two square posts and larger cone roof, west octagonal bay with cap, north tripartite windows, three gablet dormers, aqua accent trim band.

Could not fix: Identity held and Photos undigitized; seven fish-scale gables/trim unverifiable from text alone.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [13.9, 8.9, 15.9] m, ymax 8.9 m,
1462 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 08000057 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; judged on Section 7 text only, form unverifiable — HELD. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held and Photos PDF undigitized: circular wrap porch present but five Tuscan columns/two square posts, seven fish-scale gables and white/aqua trim unverifiable from text alone.
footprintProblem: unsure-match
Fix instructions: Confirm identity and obtain photos; then verify circular porch supports, north tripartite/west octagonal bays, seven gables, three chimneys, aqua trim.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 298 -> stage2 740 -> stage3 900 (monotonic detail add, no stage-4 geometry change by judge). Bbox [13.7, 8.9, 15.7] m (x/y/z), ymax 8.9 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held and Photos PDF undigitized; seven fish-scale gables and white/aqua trim are unverifiable from text alone, and aqua is over-applied to glazing/bands.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 900 -> stage5 1462; bbox [13.9, 8.9, 15.9] m (x/y/z), ymax 8.9 m; palette [[0.88, 0.86, 0.8], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.2, 0.45, 0.45]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Circular wrap porch with columns, octagonal bay and gablets follow Section 7, but undigitized/identity-held stays HELD.
