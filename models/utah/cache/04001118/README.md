---
nrhp_ref: 04001118
name: Bell--Johnson House
state: utah
county: cache
city: Richmond
address: 12 North 200 East
gers_id: 772f51f2-48b2-4014-842b-bfc9db88472a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.80214365
lat: 41.924913866666664
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001118
anchor:
  lon: -111.80214365
  lat: 41.924913866666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001c68f45954f35bc0e3b55c4766f64440a958eb7a58f35bc0012b2c5d66f644405055a18158f35bc08615b88663f64440e0ea4a1556f35bc0cddb227a63f64440f2272a1b56f35bc07ba180ed60f644409f01f56654f35bc0166646e460f644401c68f45954f35bc0e3b55c4766f64440
  bbox:
  - -111.802277
  - 41.9248319
  - -111.8020234
  - 41.9249989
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

# 04001118 — Bell--Johnson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1875 1.5-story frame drop-siding central-passage house, simple gable ridge parallel to 200 East (N-S), west facade originally symmetrical five bays, central door under steep simple-gable porch on square posts, rear c.1905 cross-wing gable with shed extensions, attached c.1940 garage salt-box roof, fish-scale shingles south gable. Photos p.1 viewed (south/west).

## Match decision

Score 34.8, dist 5.2 m, margin 6.2; east side of 200 East with west facade convergence; accepted.
Anchor = footprint ring vertex-mean (-111.80214365, 41.924913866666664),
never the NRHP point [-111.80229900399996, 41.92487118100007]. Footprint 273.9 m2,
dist 5.2 m, score 34.8, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m. 1.5-story; eave 4.6/ridge 7.6 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

West five-bay rhythm restored with enlarged windows/trim hoods and central door, steep gable porch enlarged on square posts, rear cross-wing roof lowered (6.4 to 5.7m), garage given salt-box shed roof, fish-scale south gable shown as accent shingle panel.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [21.7, 8.2, 16.2] m, ymax 8.2 m,
984 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001118 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: West five-bay symmetrical facade reads as sparse irregular openings; rear cross-wing/garage massing inflates bbox to 21.5x16.2 m and competes with the 1.5-story central-passage house.
footprintProblem: none
Fix instructions: Restore five-bay west rhythm with central door under steep gable porch on square posts; subordinate rear wing/garage, check salt-box garage roof and fish-scale south gable.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 234 -> stage2 644 -> stage3 768 (monotonic detail add, no stage-4 geometry change by judge). Bbox [21.5, 8.2, 16.2] m (x/y/z), ymax 8.2 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Rear cross-wing/garage massing and a stray dark roof plane at az0 compete with the 1.5-story central-passage house; west five-bay rhythm and steep porch remain weak.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 768 -> stage5 984; bbox [21.7, 8.2, 16.2] m (x/y/z), ymax 8.2 m; palette [[0.88, 0.86, 0.8], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: White siding/grey roof palette fits, but silhouette is messy versus the photo.
