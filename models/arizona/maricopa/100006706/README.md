---
nrhp_ref: '100006706'
name: Glaus House
state: arizona
county: maricopa
city: Paradise Valley
address: 6330 East McDonald Dr.
gers_id: 0225dcc9-2d64-4b85-8903-0a8227320a70
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94394376
lat: 33.52442625
eave_height_m: 3.4
total_height_m: 3.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006706
sculpt: sculpt.py
anchor:
  lon: -111.94394376
  lat: 33.52442625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000643db5fa6afc5bc0597f958d18c3404049dd297865fc5bc06bdf92d222c34040962f1e9466fc5bc08e53196b24c34040c554fa0967fc5bc0cacd267623c34040664925e167fc5bc03b83d08b24c34040dbe67c676afc5bc07e3c4f9720c3404076d6b8486bfc5bc09b21b0cd21c340400ac105346cfc5bc01f4ebbf31fc340406a42a4f06afc5bc05639a39c1ec340404b7fe5f76cfc5bc0eca8c53b1bc34040643db5fa6afc5bc0597f958d18c34040
  bbox:
  - -111.9441509
  - 33.5241868
  - -111.9436932
  - 33.5245528
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100006706 — Glaus House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Glaus House, Paradise Valley; NPS stub not digitized, Mapillary none within 150m. Large diagonal modern house footprint 47x22m frame, 3 contributing buildings; low flat-roof ranges + glass inferred from footprint/era, flagged.

## Match decision

Chosen GERS `0225dcc9-2d64-4b85-8903-0a8227320a70` v5, score 26.5, dist 13.5 m,
area 708.7 m². nearest 13.5m score 26.5, assumptive identity_held; 708m2 diagonal footprint is only plausible main house, 66m2 neighbour rejected as outbuilding
Anchor = footprint ring vertex-mean (-111.94394376, 33.52442625), never the NRHP point [-111.94373957399995, 33.52427481800004].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 48.0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.4 m / total 3.7 m. Palette wall [0.9, 0.86, 0.78, 1], roof [0.82, 0.8, 0.74, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): generic glass re-spaced clear of the door, north/east/west elevations fenestrated, carport slab/beam attached with wood posts, flat parapets; form remains flagged inference. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 100006706 Glaus House

Scores: 2.5/2/2/2.5/2.5 = 2.30
Verdict: HELD
Largest discrepancy: assumptive identity plus wholly inferred low flat-roof glass ranges — no digitized NPS, no Mapillary, form invented from diagonal footprint
footprintProblem: none

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Weakest/inferred: NPS stubs, Mapillary none within 150m per README; 3 contributing buildings, large 47x22m diagonal footprint. Renders front/opposite; renderer ignores stucco TEXTURE, pale flat roofs [0.82,0.80,0.74] dominate.

## Critique
Massing: three rectangular flat ranges + carport slab inside diagonal bbox, not following irregular outline. Openings: invented wide dark glass south only, bowtie panels, north/east largely blank. Features: carport posts/slab and band invented, accent-black posts. Materials: pale stucco/flat roof inferred, capped. Footprint: assumptive nearest 13.5m score 26.5, identity_held cap; modelled bbox within footprint bbox but ranges unverified.

## Regression / detail check
Regression/detail: no defining feature can be verified; detached-looking carport slab, pale flat-roof shards, bowtie glass. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 2.5/2.5/2.5/2.5/2.5 = 2.50
Verdict: HELD
Largest discrepancy: assumptive identity plus wholly inferred low flat-roof glass ranges — no digitized NPS, no Mapillary, form invented from diagonal footprint
footprintProblem: none

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Openings are now small regular dark panels with no bowtie, carport slab/beam/posts attached into east range, pale inset flat roofs behind parapets, bbox in footprint bbox. Still three unverified ranges inside a diagonal 47x22m footprint for 3 contributing buildings, assumptive nearest-match identity_held cap; no defining feature can be verified. Accent dark glass only; stucco texture ignored by renderer.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
