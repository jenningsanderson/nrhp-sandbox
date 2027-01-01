---
nrhp_ref: 566
name: Whittier School
state: utah
county: cache
city: Logan
address: 280 North 400 East
gers_id: af12ae97-d370-4771-a9be-4c745868efde
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.82390174
lat: 41.73658102
eave_height_m: 8.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001066
anchor:
  lon: -111.82390174
  lat: 41.73658102
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009da1139dc0f45bc0150c9d8d4bde44406e1d77a5c0f45bc0b9abb24a44de44400c59ddeab9f45bc084f4143944de4440187ac4e8b9f45bc0422d61c845de4440cb6ceb02b9f45bc018aeb3c645de4440a1ed3d01b9f45bc047fe052747de4440d24c9c81b6f45bc0a001502047de44402c50e67ab6f45bc091f936b34cde44401d31c4fbbbf45bc074b279c14cde44407c5006fdbbf45bc0f191de814bde44409da1139dc0f45bc0150c9d8d4bde4440
  bbox:
  - -111.8242582
  - 41.736457
  - -111.8236377
  - 41.7367174
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001066 — Whittier School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1908 two-story brick/stone foursquare school facing west, pyramidal hipped roof with gablet on three elevations, large round-arched recessed entry + Palladian window centre west, two levels paired windows each side, belt course, stone sills, paneled chimneys flanking pediment/gablets, wide eaves/fascia. Photos p.1 viewed (SW view). East portion of trace modelled as lower wing (inference).

## Match decision

Named candidate 'Whittier Community Center', point-in-footprint, score 103.8, margin 103.8; accepted.
Anchor = footprint ring vertex-mean (-111.82390174, 41.73658102),
never the NRHP point [-111.82400173699995, 41.73665519300005]. Footprint 1225.9 m2,
dist 0.0 m, score 103.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Whittier Community Center. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 13.2 m. 2-story school; eave 8.6/ridge 13.2 scaled from photo vs footprint; Overture h 6.97 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Pyramidal main roof (apex 14.4m) replacing low hip, gablets enlarged to 3.4m wide on W/S/N, west arched entry enlarged with stone surround and Palladian window enlarged with centre mullion, east wing shrunk in plan (V .14-.97 to .25-.86 of trace).

Could not fix: East wing remains inference (nomination plan does not resolve it); kept lower/subordinate.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [51.3, 14.4, 24.7] m, ymax 14.4 m,
2720 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 00001066 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7 viewed. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Pyramidal foursquare roof with gablets on three elevations flattened to a low hip over a long rectangle plus inferred lower east wing; round-arched entry/Palladian centre is token-sized, not the symmetrical west focus.
footprintProblem: none
Fix instructions: Raise/steepen main roof to pyramidal form with readable gablets, enlarge arched recessed entry + Palladian window, verify east wing against nomination plan/photos or shrink it; keep narrow paired windows (documented).
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 600 -> stage2 1932 -> stage3 2400 (monotonic detail add, no stage-4 geometry change by judge). Bbox [51.3, 13.6, 27.8] m (x/y/z), ymax 13.6 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Roof still reads as a low hip over a long rectangle, not the pyramidal foursquare roof with gablets on three elevations (Section 7); arched entry/Palladian centre remains token at az180 and the inferred east wing still competes.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 2400 -> stage5 2720; bbox [51.3, 14.4, 24.7] m (x/y/z), ymax 14.4 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Paired windows/chimneys and brick palette are present, but the defining roof/entry hierarchy is not recovered.
