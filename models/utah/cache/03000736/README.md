---
nrhp_ref: 786910
name: Elite Hall
state: utah
county: cache
city: Hyrum
address: 98 W. Main St.
gers_id: fde2f26a-ccd3-44d8-9e1d-d87586fea693
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8576948
lat: 41.634408575
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000736.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000736.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000736
anchor:
  lon: -111.8576948
  lat: 41.634408575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000daba8a7be2f65bc0122741c92ed14440743a353ce2f65bc0a7c17e9939d14440729e5676e6f65bc00626dcd039d14440435fd5b4e6f65bc0dccbc7ff2ed14440daba8a7be2f65bc0122741c92ed14440
  bbox:
  - -111.8578312
  - 41.6342403
  - -111.8575583
  - 41.6345769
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

# 03000736 — Elite Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1917 two-story two-part commercial-block brick dance hall 70x122 ft, painted light grey, south primary facade bilaterally symmetrical tripartite with centre stepped back, large hipped-roof canopy on two square stuccoed columns over entry, coupled windows with heavy concrete sills, projecting brick frameworks, wide corbelled frieze/parapet with patterned I/[ designs, flat roof behind parapet. Photos p.1 viewed (south facade).

## Match decision

Point-in-footprint, score 90.0, margin 89.7; accepted.
Anchor = footprint ring vertex-mean (-111.8576948, 41.634408575),
never the NRHP point [-111.85775667499996, 41.63444925400006]. Footprint 783.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.8 m, total 9.6 m. 2-story dance hall; parapet 9.6 from photo proportions; Overture h 5.09 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Entry canopy rebuilt full-scale: 7.7m wide, projecting 2.4m south, hipped roof to 6.7m on two 0.68m square stuccoed columns with capitals/entablature; tripartite south pilasters, coupled windows, corbelled accent frieze, patterned parapet merlons + stepped centre parapet.

Could not fix: Canopy projects beyond trace south edge (trace does not include full canopy depth).

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [21.8, 10.2, 39.4] m, ymax 10.2 m,
2458 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 03000736 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south facade) + Section 7; bbox 21.8x37.4 m matches 70x122 ft. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/2/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Defining large hipped-roof entry canopy on two square stuccoed columns is a token flat slab; tripartite symmetrical south facade, corbelled frieze/parapet patterning absent.
footprintProblem: none
Fix instructions: Build full hipped canopy on two square columns at centre, restore tripartite facade rhythm with coupled windows/heavy sills, add patterned frieze/parapet band.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 576 -> stage2 1506 -> stage3 1826 (monotonic detail add, no stage-4 geometry change by judge). Bbox [21.8, 9.6, 37.4] m (x/y/z), ymax 9.6 m. Palette wall/roof/trim/accent = [[0.62, 0.62, 0.6], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Hipped entry canopy is present at az0 but still small against the documented large sidewalk canopy on two square stuccoed columns; tripartite stepping, corbelled frieze and patterned parapet remain weak on a uniform grey slab.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1826 -> stage5 2458; bbox [21.8, 10.1, 39.4] m (x/y/z), ymax 10.1 m; palette [[0.62, 0.62, 0.6], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Massing/footprint and light-grey palette fit; south-facade identity detail is under-modelled.
