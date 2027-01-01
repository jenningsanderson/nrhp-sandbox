---
nrhp_ref: 80003893
name: Wellsville Tabernacle
state: utah
county: cache
city: Wellsville
address: 75 S. 100 East St.
gers_id: 0a0959dc-0aee-46d1-9153-32840f4bbe59
overture_version: 2
status: finished
held_reason: null
lon: -111.93267365
lat: 41.63739972142857
eave_height_m: 10.5
total_height_m: 21.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003893.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003893.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003893
anchor:
  lon: -111.93267365
  lat: 41.63739972142857
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000e8bb00a0affb5bc08b8e3fac92d14440fa15212baefb5bc0681481a092d144402a9abd22aefb5bc04fb2d5e594d14440424fb978aefb5bc00df159e894d144403617c968aefb5bc082cd943199d144400531d0b5affb5bc011887c3c99d144401152b7b3affb5bc0227da4d299d14440c868d3c7b2fb5bc093f0ceeb99d14440bc47ecc9b2fb5bc076f1c86999d144409dc94807b5fb5bc040683d7c99d1444009217b18b5fb5bc0d839bcd694d144400a1346b3b2fb5bc0e4439ac294d1444087904eb8b2fb5bc0a3b6685c93d14440297d7c9daffb5bc09d83674293d14440e8bb00a0affb5bc08b8e3fac92d14440
  bbox:
  - -111.9329282
  - 41.6372872
  - -111.9325034
  - 41.6375098
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003893 — Wellsville Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Tabernacle 65x115 ft cross gable north projecting slightly, tower southeast corner dominates main facades pinnacles corners pierced blind pointed arches, gabled roofs verticality, buttresses corners+windows three facades capped short octagonal pinnacles, main entrance centred under large window east wall, three facades gabled roof framing large Gothic window corbeled pointed arches, raised rusticated sandstone foundation brick painted white, tower lowered central spire reduced after 1959 fire, one-story extension north. Photos p.1 viewed (distant from south, spire).

## Match decision

Named candidate 'Wellsville Tabernacle', point-in-footprint, score 115.0, margin 99.5; accepted.
Anchor = footprint ring vertex-mean (-111.93267365, 41.63739972142857),
never the NRHP point [-111.93283826199996, 41.637467153000046]. Footprint 678.1 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap'],
name Wellsville Tabernacle. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.5 m, total 21.0 m. Tower/spire 21.0 (lowered after 1959 fire), eave 10.5/ridge 15.5 from text/photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

SE tower raised to full mass (18.5m) with lowered central pyramid spire to 24.5m, octagonal corner/buttress pinnacles, pierced blind Gothic arches in trim on tower, large Gothic windows in three facades incl. cross-gable north projection, rusticated accent foundation with trim water table.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [34.7, 24.5, 24.5] m, ymax 24.5 m,
2276 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 80003893 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 distant + Section 7; 65x115 ft proportions correct. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: SE tower/spire reduced to token cylinder cap; buttress pinnacles and pierced blind pointed arches absent, cross-gable north projection weak.
footprintProblem: none
Fix instructions: Full SE tower with lowered central spire (post-1959), corner buttresses with octagonal pinnacles, large Gothic windows in three gabled facades, rusticated foundation.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 984 -> stage2 1260 -> stage3 1498 (monotonic detail add, no stage-4 geometry change by judge). Bbox [34.7, 21.0, 24.5] m (x/y/z), ymax 21.0 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Pierced blind pointed arches on the tower are weak and the only photo is distant, so detail is text-led.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1498 -> stage5 2276; bbox [34.7, 24.5, 24.5] m (x/y/z), ymax 24.5 m; palette [[0.88, 0.86, 0.8], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: 65x115 ft cross-gable massing, dominant SE tower with lowered spire/pinnacles, buttress pinnacles, large Gothic windows, white-painted brick and rusticated foundation match Section 7.
