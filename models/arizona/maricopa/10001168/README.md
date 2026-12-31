---
nrhp_ref: '10001168'
name: Morgan, David--Bronson, Earl A., House
state: arizona
county: maricopa
city: Phoenix
address: 8030 N Central Ave
gers_id: e6e8cfc0-4234-4149-8dd5-5627b2945cc2
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07454011
lat: 33.55423871
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10001168.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10001168.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10001168
sculpt: sculpt.py
anchor:
  lon: -112.07454011
  lat: 33.55423871
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001a000000a846f993c2045cc0f6d03e56f0c64040e43334f9c1045cc0de8e705af0c6404061b13cfec1045cc0b4efe599f2c64040a213f879c2045cc060f18a96f2c640408bd1297ec2045cc0f4d83b48f4c64040ae5f5562c3045cc0e29b5c42f4c6404013affc43c4045cc0651e543df4c640409c4dec46c4045cc0cac91f67f5c6404077e79a13c5045cc04d4c1762f5c64040b9a81611c5045cc0d6636c32f4c64040127bb2acc5045cc0eea53a2ef4c64040d6be25a5c5045cc01a0346f2f0c64040d6766e35c6045cc0c604ebeef0c6404095b5f237c6045cc0552f641af2c640408eaacbcec7045cc05a345310f2c640403bac70cbc7045cc01a790f86f0c640403f60d4a4ca045cc0e4c17174f0c6404003a4479dca045cc0e03ebcf8ecc64040cfde7426c8045cc0ec76ac08edc6404082fc112bc8045cc05036e50aefc640403cfa5faec5045cc05c6ed51aefc64040127bb2acc5045cc04b4b9b60eec64040e3440598c3045cc09844076eeec640400dc4b299c3045cc0af9a4242efc64040ea077591c2045cc05697f848efc64040a846f993c2045cc0f6d03e56f0c64040
  bbox:
  - -112.0748684
  - 33.5541068
  - -112.0743392
  - 33.5543641
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10001168 — Morgan, David--Bronson, Earl A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Morgan-Bronson House 1927 Moderne/Pueblo, Section 7 read: one-story stucco adobe U-plan courtyard, flat roof low parapets varying heights, front/east facade ~60ft undulating bays, prominent tile-trimmed chimney, small deeply recessed high windows. Footprint 658m2/49m merged with guesthouse+carport west; modelled documented main house at east end, shrink flagged.

## Match decision

Chosen GERS `e6e8cfc0-4234-4149-8dd5-5627b2945cc2` v2, score 25.7, dist 14.3 m,
area 658.4 m². nearest 14.3m score 25.7 assumptive identity_held; merged footprint shrunk to documented 60ft frontage
Anchor = footprint ring vertex-mean (-112.07454011, 33.55423871), never the NRHP point [-112.07418636299997, 33.55425626600004].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence; flat panel openings on modelled walls.
3. Refinement: bands/parapets, chimneys within total height, porches/carports attached with posts, vigas/signage only as documented (blank pale sign where used).

Heights eave 3.6 m / total 5.2 m. Palette wall [0.9, 0.85, 0.76, 1], roof [0.85, 0.81, 0.74, 1], texture stucco;
accent is dark glass only. Gaps/inference flagged in held_reason and Evidence above;
unseen elevations follow the documented rhythm.

- Stage 5 (fix round, addressing judge's largest discrepancy): large front windows replaced by small deeply recessed high paired casements on the undulating bays with faux lintels, overlapping openings removed, courtyard faces fenestrated, chimney tile band. Systemic: flat dark strip-panel openings (fine sub-panels, trim backing, no bowtie/X fan triangulation) on panelized walls/roofs so no wall/roof shard crosses an opening; accent is dark glass only, posts/rails/vigas in wood/trim tones; porches/carports/vigas/dormers attached and seated, chimneys seated within total height; flat roofs pale inset behind parapets; modelled bbox within footprint. Regression vs stage-3: same massing/identity/GERS/footprint/anchor, no complexity added without evidence (inferred-evidence refs stay within flagged inference); caps (identity/complex/merged/inference) unfixable in this round and unchanged. `rounds/stage-5.gltf` = `candidate.gltf`, verified no-arg run.

## Judge reviews

# Judge — 10001168 Morgan, David--Bronson, Earl A., House

Scores: 3/2/2.5/3.5/2 = 2.60
Verdict: HELD
Largest discrepancy: merged footprint deliberately shrunk to east main house; large front windows contradict small deeply recessed high windows
footprintProblem: merged

Independent judge (did not sculpt), tranche az8-3. Pass bar mean>=3.5, none<3, footprint>=3. Scores are massing/openings/features/materials/footprint.

## Evidence
Real Section 7: 1927 Moderne/Pueblo one-storey stucco adobe U-plan courtyard, flat low parapets varying heights, east facade ~60ft undulating bays, tile-trimmed prominent chimney, paired casements, two small deeply recessed high windows left front. Renders; renderer ignores stucco TEXTURE, pale flat roofs.

## Critique
Massing: U ranges around courtyard, varying parapets minimal. Openings: large 1.7m east windows plus overlapping high small windows at t0.82/0.88/0.90, bowtie cluster. Features: undulating bay boxes protrude, chimney tile trim not legible/absent in render, faux lintels absent. Materials: stucco palette good. Footprint: merged 658m2/49m with guesthouse+carport, modelled 20x20m east portion only, cap.

## Regression / detail check
Regression/detail: overlapping openings regression; pale flat-roof shards, blank courtyard faces. Script==candidate stage-3. Window/opening regularity checked in sculpt.py as well as renders; dark accent glass panels repeatedly triangulate as bowtie/X shapes and wall/roof shards cross openings — scored as geometry, not renderer texture (renderer ignores TEXTURE, palette judged from README/sculpt.py).

## Re-judge — stage-5 (separate re-judge, tranche az8-3)

Final scores: 3/3.5/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: merged footprint deliberately shrunk to east main house, omitting guesthouse/carport west extent
footprintProblem: merged

Independent re-judge (separate from sculptor/judge/fixer). Candidate = stage-5 (candidate.gltf hash = rounds/stage-5.gltf), front+opposite renders vs cache-az8-3 evidence/README palette, stage-3 front render for regression. Scores massing/openings/features/materials/footprint; pass mean>=3.5, none<3, footprint>=3; caps honest for assumptive/merged/complex/reassigned/inferred identity or form. Renderer ignores TEXTURE; openings also checked in sculpt.py.

Overlapping large windows fixed: small deeply recessed high windows on undulating east bays with trim frames, paired casements, no overlap, U-plan courtyard elevations modelled opposite, chimney present, pale inset flat roofs, clean panels no bowtie, accent dark glass only. Merged/assumptive cap is decisive: modelled ~20m east portion vs 658m2/49m merged footprint. Stucco palette good, texture ignored.

Regression/detail check: compared stage-5 vs stage-3 — strip-panel openings remove bowtie/X wall shards without irregular overlapping complexity; accent is dark glass only (posts/rails/vigas wood/trim); attached/seated porch, vigas, dormers and chimneys checked front+opposite; pale inset flat roofs sit behind parapets where claimed; modelled bbox checked against footprint. Silhouette details (turret vs tower, dormer placement, ramp, arcade, oriel, sleeping porch, parapet gable) checked against Section 7/README evidence as noted above.
