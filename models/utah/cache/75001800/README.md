---
nrhp_ref: 75001800
name: Logan Tabernacle
state: utah
county: cache
city: Logan
address: Bounded by Center, 1st North, Main, and 1st East Sts.
gers_id: b96f8474-c8b8-48fd-aa1a-43b553d1b26e
overture_version: 3
status: finished
held_reason: null
lon: -111.83394885
lat: 41.732309625
eave_height_m: 11.5
total_height_m: 41.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001800.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001800.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001800
anchor:
  lon: -111.83394885
  lat: 41.732309625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c45c52b55df55bc00f779a71bfdd4440d8ae1a9565f55bc0861dc6a4bfdd4440a2258fa765f55bc08f0c8343b9dd44402fb484c65df55bc018665710b9dd44400635d7c45df55bc030606e9cb9dd4440426ac9995cf55bc0f4a3e194b9dd44400092448a5cf55bc0c2f3f7f7bedd4440237c94b65df55bc0feaf84ffbedd4440c45c52b55df55bc00f779a71bfdd4440
  bbox:
  - -111.8343295
  - 41.7322102
  - -111.8337732
  - 41.732411
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 75001800 — Logan Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Dark stone tabernacle rectangular 65x150 ft, simply gabled box engaged central tower front (west) facade height to top of tower 135 ft, buttresses alternating-colour stone, white stone quoins corners + window/door bays, molded cornice full return, vestry extends from tower small stone pinnacles, soaring windows central mullions segmented arches, round Star-of-David window tower, wooden lantern/steeple ornately milled golden dome finials. Photos p.1 viewed (south side, tower left/west).

## Match decision

Named candidate 'Logan Tabernacle', point-in-footprint, score 115.0, margin 115.0; accepted.
Anchor = footprint ring vertex-mean (-111.83394885, 41.732309625),
never the NRHP point [-111.83404599299996, 41.73225936700004]. Footprint 967.7 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Logan Tabernacle. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.5 m, total 41.0 m. Tower 135 ft = 41.1 m per nomination; eave 11.5/ridge 16.5 from photo; Overture h 11.62.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

White stone quoins at tower corners, alternating trim buttress dressings, paired arched sash with mullions on both sides, molded cornice/dentils, Star-of-David disc tower window, wooden lantern columns with golden (accent) dome and finial; 135ft tower height kept.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [46.2, 42.6, 22.4] m, ymax 42.6 m,
4286 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 75001800 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south side) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: White stone quoins at corners and window/door bays, alternating-colour buttresses and molded cornice weak; side windows tall slits vs paired sash in photo, lantern dome dark cone vs ornate wooden lantern/golden dome.
footprintProblem: none
Fix instructions: Add white quoins/bay dressings, buttresses, cornice return, paired windows with central mullions/segmented arches, Star-of-David tower window, lantern with golden dome/finials; tower height 135 ft correct.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 1110 -> stage2 1806 -> stage3 2026 (monotonic detail add, no stage-4 geometry change by judge). Bbox [46.1, 41.0, 21.8] m (x/y/z), ymax 41.0 m. Palette wall/roof/trim/accent = [[0.43, 0.4, 0.37], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Lantern is narrow and side paired sash reads as gold slits at az180; alternating buttress colour is subtle.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 2026 -> stage5 4286; bbox [46.2, 42.6, 22.4] m (x/y/z), ymax 42.6 m; palette [[0.43, 0.4, 0.37], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.65, 0.5, 0.18]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: 65x150 ft gabled box, engaged west tower to 42.6 m (~135 ft documented with lantern), white quoins, cornice, Star-of-David disc and golden dome match Section 7/photo.
