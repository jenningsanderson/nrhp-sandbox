---
nrhp_ref: 100006935
name: Borden Company Plant
state: utah
county: cache
city: Logan
address: 290 South 400 West
gers_id: 74f6daa6-5034-4545-acdb-48b1e77b6ce0
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84489470000001
lat: 41.72658839
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006935
  shpo_nomination: https://history.utah.gov/wp-content/uploads/2021/05/PRES-UT_Cache-County_Borden-Co-Plant_form-compressed.pdf
anchor:
  lon: -111.84489470000001
  lat: 41.72658839
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009d41e84512f65bc061ef0fa507dd444052fea4901af65bc0795ff0c407dd44404c10bfac1af65bc05edfe23cf7dc44400b1ef00a0ef65bc0a5773b0cf7dc444052e45afe0df65bc0787e5182fedc4440cddc8d4f12f65bc019761893fedc4440e51e5c4b12f65bc070e3bb3901dd444080bb479110f65bc05fa6dc3301dd44400f5f268a10f65bc0aa317c9f05dd4440f13f434912f65bc0502e32a605dd44409d41e84512f65bc061ef0fa507dd4440
  bbox:
  - -111.8453781
  - 41.7262893
  - -111.8446041
  - 41.7267996
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006935 — Borden Company Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1904-45 two-story yellow-pink brick factory/warehouse five phases, concrete foundation membrane/flat roof behind corbelled parapet stepped parapet west addition, arched rowlock hoods + flat lintels, daylight factory metal-sash windows dense bays, monitor of factory windows on roof north end, tall one-story southeast wing eight bays colossal piers horizontal windows loading doors east, chimney. NPS Text/Photos undigitized; Utah SHPO nomination PDF text+photos used.

## Match decision

Named candidate 'Borden Lofts', point-in-footprint, score 104.1, margin 101.2; accepted.
Anchor = footprint ring vertex-mean (-111.84489470000001, 41.72658839),
never the NRHP point [-111.84506499999998, 41.726301000000035]. Footprint 3032.3 m2,
dist 0.0 m, score 104.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Borden Lofts. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m. 2-story factory; parapet 9.4, monitor 11.4 from SHPO photos; Overture h 6.69 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Phases differentiated: SE wing raised to tall 10.8m with colossal piers, loading doors and horizontal factory windows, north roof monitor given factory-window rows and gable cap, corbelled/stepped parapet, chimney raised, dense daylight sash rows, yellow-pink brick.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [62.2, 15.0, 55.1] m, ymax 15.0 m,
4818 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 100006935 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: SHPO text/photos in cache (NPS undigitized). Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Five-phase factory flattened to uniform flat-roof slabs; roof monitor dark/token, tall SE wing with colossal piers/loading doors and stepped parapet not distinguished, dense daylight sash reduced to slits.
footprintProblem: none
Fix instructions: Differentiate phases/heights, monitor of factory windows at north roof, SE wing piers/horizontal windows/loading doors, corbelled/stepped parapet, chimney; verify yellow-pink vs cream brick.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 1912 -> stage2 2980 -> stage3 3552 (monotonic detail add, no stage-4 geometry change by judge). Bbox [62.2, 12.6, 54.6] m (x/y/z), ymax 12.6 m. Palette wall/roof/trim/accent = [[0.76, 0.62, 0.48], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Five-phase factory still reads as flat-roof slabs; tall SE wing with colossal piers/loading doors, roof monitor and chimney remain token versus SHPO photos (tall stack).
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 3552 -> stage5 4818; bbox [62.2, 15.0, 55.1] m (x/y/z), ymax 15.0 m; palette [[0.78, 0.6, 0.44], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Dense daylight sash on the front, stepped/corbelled parapet and yellow-pink brick improved; phase differentiation is insufficient.
