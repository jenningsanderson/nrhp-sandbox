---
nrhp_ref: '79000801'
name: Episcopal Church of the Redeemer
state: idaho
county: lemhi
city: Salmon
address: 1st, North, and Fulton Sts.
gers_id: ccfb0383-30c4-42f1-aa81-260947cec52d
overture_version: 2
status: held
lon: -113.90134015
lat: 45.178930975
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000801
sculpt: sculpt.py
anchor:
  lon: -113.90134015
  lat: 45.178930975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000950b957fad795cc0a752584ee7964640ac6f05b9b0795cc035ed629ae9964640995d9c9db1795cc0efeab01de796464083f92b64ae795cc0cc90cfd0e4964640950b957fad795cc0a752584ee7964640
  bbox:
  - -113.9014658
  - 45.1788579
  - -113.9012145
  - 45.179004
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000801 — Episcopal Church of the Redeemer

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story rustic stone church, rectangular nave two gabled entry bays at right angles, Gothic openings stained glass, Celtic crosses on roofs, cedar shake gable, large south window tracery, four west lancets. Photo front from southeast.

## Match decision

Name identity ccfb0383 'Episcopal Church-Redeemer' name-sim0.88 area162.8m2 h6.3 dist107.7m point displaced; rejected nearest f75b2088 courthouse footprint dist19m. Flagged point-offset. Chosen GERS `ccfb0383-30c4-42f1-aa81-260947cec52d` v2, score 21.9,
dist 107.7 m, area 162.8 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-113.901340150, 45.178930975), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.43×17.34 m block on footprint axes (u at 243.4°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 8.4 m from nomination form and
photo proportion. Palette wall [0.62, 0.58, 0.52, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture ashlar. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: all Gothic openings seated on the nave wall planes (previously on the wider entry-bay envelope, floating off-plane); enlarged end tracery window, four regular lancets per nave side clear of the projecting entry bays, entry doors on bay outer faces, Celtic crosses on nave and both entry bays. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Narrower nave so both entry bays project 1.8 m with distinct taller gables and barge bands (clearer roof junction); tracery rebuilt as tall light + side lights + rose disc with mullions; dark stained-glass lancets (no pale X). Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 79000801 Episcopal Church of the Redeemer (lemhi, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Gothic openings are detached/floating at wall edges and the large south tracery window is not legible; cross-gable massing is jumbled
footprintProblem: none

Photo: rustic stone nave, steep shake roof, two gabled entry bays at right angles, Celtic crosses, large pointed south window, four west lancets. Model has steep gables/crosses/stone palette and name-identity footprint (point displaced 108 m, rejected courthouse footprint correctly), but windows sit off-plane. Fix: seat lancets in walls, enlarge south window, clarify nave/entry-bay junction.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Entry bays barely project and roof planes merge jumbled; lancets are pale X shapes and large south tracery reads as a plain triangle
footprintProblem: none

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Projecting entry bays, lancets and tracery improved, but roof-plane junction remains jumbled and side annex openings sparse vs stone Gothic photo
footprintProblem: none
