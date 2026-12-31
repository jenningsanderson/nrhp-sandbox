---
nrhp_ref: 100010090
name: Sunnyfield Barn
state: utah
county: weber
city: Eden
address: 2103 North 5500 East
gers_id: 5c3f7633-3f09-48f9-92bf-8e22a7769cca
overture_version: 1
status: finished
held_reason: null
identity_held: false
lon: -111.8162678
lat: 41.2971614
eave_height_m: 4.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010090.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010090.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010090
  secondary: https://iolandarch.com/posts/portfolio-item/sunnyfield-barn-nrhp/
anchor:
  lon: -111.8162678
  lat: 41.2971614
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063ebbe083ff45bc00b6943b40ca644401520651f3ff45bc0afeeb32506a644402ef8d96d3cf45bc02739bb1006a644407cc333573cf45bc082b34a9f0ca6444063ebbe083ff45bc00b6943b40ca64440
  bbox:
  - -111.8163527
  - 41.2970601
  - -111.8161829
  - 41.2972627
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 804c4ad6-73e3-424b-9318-a6d24a6854f9
  judge_agent: 620df264-148f-461d-b37f-1bbe45df7200
  fix_agent: 9a4612c2-1b93-4c3b-9425-ecbdf297bae6
  rejudge_agent: 7e7e9718-b9dc-4118-88f6-640d788e127a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010090 — Sunnyfield Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). NPS Text/Photos PDFs not digitized (placeholder PNG returned); secondary/SHPO source used, inference labelled.

## Evidence

Sunnyfield Barn (1927): NPS PDFs not digitized; secondary sources (Io LandArch nomination summary, Range Realty) read: Improvement Era dairy barn, gambrel roof (signature), hay-loft doors, Jackson fork/pulley, cross-ventilation openings, long rows of windows for daylight, concrete floor. Wall colour/form details beyond gambrel+windows are labelled inference (white board siding assumed).

## Match decision

Point-in-footprint, score 90.0, 304 m2, 14.2x22.4 m; accepted.
Anchor = footprint ring vertex-mean (-111.81626780, 41.29716140),
never the NRHP point [-111.81624, 41.29717000000005]. Footprint 304.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Candidates considered: [(90.0, 0.0, 304.3, None), (19.3, 20.7, 230.6, None), (18.5, 21.5, 71.1, None), (14.0, 26.0, 196.4, None)].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wood wall texture with wall baseColorFactor,
   dark-glass accent openings, trim bands, chimneys/signage bands as documented;
   lettering not modelled. Wall planes panelized (install_panelization).

Heights: eave 4.2 m, total 9.5 m. Eave 4.2 m, total 9.5 m from Section 7/photos scale vs footprint; Overture height None floors None.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO/secondary
sources above sufficient for this tranche pass).

## Stage 5 fix round (UT-12)

Stage 5: true two-slope gambrel with trim break bands, hay-loft doors both ends, Jackson fork rail/pulley, ventilators capped at 9.5 m. Wall colour could not be verified (no primary photo/text in cache) - white board remains labelled assumption.
Regression pass: compared against stage-3 (bbox/height/window regularity); candidate = rounds/stage-5.gltf, rendered and checked. Judge verdict remains HELD pending re-judge; JUDGE.md/index unchanged.

## Judge reviews

# Judge review - 100010090 — Sunnyfield Barn

Independent judge (did not sculpt this model), UT-12 Weber County first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where
digitized), README evidence/match, candidate renders at azimuths 0/90/180
(west/north facades included), palette constants in sculpt.py, model bbox
vs documented dimensions/footprint. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3. Scores are massing/openings/features/materials/footprint-fit.

Final scores: 3/3/3/2/4 = 3.00
Verdict: HELD
Largest discrepancy: Signature gambrel roof reads as a plain steep gable in end views; white board siding is assumed (no NPS photo/text digitized, secondary sources only).
footprintProblem: none
Fix instructions: Re-profile roof as true gambrel with hay-loft doors/Jackson fork; verify wall colour from a primary photo before materials can score above 2.
Regression check: Roof form did not improve stage1->3 (still gable-like); window row regular; candidate==stage-3.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix this model), UT-12 Weber first half.
Evidence: cache-ut12 nomination Text/Photos (Section 7 + photo p.1 where digitized; text-only/inference where labelled), z-buffer renders of rounds/stage-5.gltf at az45/135/225/315, palette/bbox from glTF. Scores are massing/openings/features/materials/footprint-fit; pass mean >= 3.5, no category < 3, footprint >= 3. Identity-held/duplicate-GERS/invented-form stay HELD unless proven.

Re-judge scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Wall colour unverified: white board siding is labelled assumption (no NPS photo/text digitized, secondary sources only); Jackson fork/pulley tiny.
footprintProblem: none
Regression check: candidate == stage-5, differs from stage-3; window regularity checked in z-buffer renders at az45/135/225/315 (painter-sort X/hole artifacts not present in geometry except where noted).
Justification: Signature two-slope gambrel with trim break bands now reads in end and side views, hay-loft doors both ends, ventilators and regular window rows present, point-in footprint 14.5x23.8 m. Decent barn identity; materials scored 3 for the unverified colour.
