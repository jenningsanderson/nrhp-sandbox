---
nrhp_ref: 75001801
name: Logan Temple
state: utah
county: cache
city: Logan
address: Between 2nd and 3rd East and 1st and 2nd North
gers_id: 913f1872-7c77-4ee3-9206-751fed09b571
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.827966464
lat: 41.734147
eave_height_m: 26.0
total_height_m: 51.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001801
anchor:
  lon: -111.827966464
  lat: 41.734147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a00000068f1bd1afbf45bc0c669882afcdd4440d783ee37fff45bc073993f4bfcdd4440c4fbbb8800f55bc002542756fcdd44404d9aab8b00f55bc0677bf486fbdd44400575801601f55bc0e5f8fc8bfbdd444088afc0a101f55bc0a92803acfadd444029907ea001f55bc01b5aaec8f9dd44401750036102f55bc0f1da00c7f9dd4440f9f13c5d02f55bc0e7dc92c1f6dd4440c46b4da901f55bc0a51b17c4f6dd44409aec9fa701f55bc077cbc463f5dd44403bfe0b0401f55bc0536baba3f4dd44401282fa3b00f55bc0412ecc9df4dd44409b20ea3e00f55bc01296c2cdf3dd444051b52792f9f45bc09bef969af3dd444069f7f58df9f45bc0231521d0f4dd4440999537d1f8f45bc0c42055b9f5dd44402d550ed2f8f45bc0bd2fd39bf6dd4440b11fbd3cf8f45bc052efa99cf6dd44403abeac3ff8f45bc05d63e135f9dd4440aae91fe9f8f45bc033e43334f9dd44400a0962eaf8f45bc06839758afadd4440f783cb74f9f45bc0c7551b52fbdd44405c2f979efaf45bc02c91555bfbdd4440d390a79bfaf45bc0736b2d27fcdd444068f1bd1afbf45bc0c669882afcdd4440
  bbox:
  - -111.8282702
  - 41.7339967
  - -111.8276512
  - 41.7342632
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

# 75001801 — Logan Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Stone temple main building 171 ft long 95 ft wide 86 ft at the square, octagonal tower each corner 100 ft high, large square tower each end west 165 ft east 170 ft, massive buttresses, crenellated battlement tops towers + side walls fortress-like modified Gothic, Roman-arched window bays Gothic mullions. Photos p.1 viewed (west end tower).

## Match decision

Named candidate 'Logan Utah Temple', point-in-footprint, score 110.7, margin 88.1; accepted.
Anchor = footprint ring vertex-mean (-111.827966464, 41.734147),
never the NRHP point [-111.82805752099995, 41.73410408600006]. Footprint 1253.7 m2,
dist 0.0 m, score 110.7, sources ['OpenStreetMap'],
name Logan Utah Temple. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 26.0 m, total 51.8 m. East tower 170 ft=51.8 m, west 165 ft, corner towers 100 ft, walls 86 ft at square per nomination; Overture h 52.0.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Cream cupolas removed; end towers raised to documented heights (165/170ft with crenellated parapets/merlons), corner octagonal towers crenellated, side-wall battlements added, massive square buttresses, Roman/Gothic arched bays with mullions; footprint kept.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [52.1, 52.2, 30.3] m, ymax 52.2 m,
7204 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 75001801 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (west tower) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/2/3/5 = 3.40
Verdict: HELD
Largest discrepancy: End towers topped with cream cylinders/cupolas — documented towers are crenellated/battlement-topped with no cupolas; corner octagonal towers and massive buttresses simplified to cylinders, side-wall battlements absent.
footprintProblem: none
Fix instructions: Remove cupolas, crenellate end/corner towers and side walls, square massive buttresses, Roman-arched bays with Gothic mullions; heights/footprint (171x95 ft, 165/170 ft towers) are correct.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 3452 -> stage2 4548 -> stage3 4824 (monotonic detail add, no stage-4 geometry change by judge). Bbox [52.2, 51.8, 30.0] m (x/y/z), ymax 51.8 m. Palette wall/roof/trim/accent = [[0.56, 0.53, 0.47], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: End towers are plain crenellated slabs versus the tiered, ornate towers in the photo; side-wall battlements and corner octagonal towers remain simplified.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 4824 -> stage5 7204; bbox [52.1, 52.2, 30.3] m (x/y/z), ymax 52.2 m; palette [[0.56, 0.53, 0.47], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Cupolas correctly removed; documented tower heights, crenellations, massive buttresses and arched bays improved, but tower identity detail is weak.
