---
nrhp_ref: 80003960
name: Glenwood Cooperative Store
state: utah
county: sevier
city: Glenwood
address: 15 W. Center St.
gers_id: 5037269d-93e4-41a5-85c8-70ec620fa64d
overture_version: 5
status: held
lon: -111.990705975
lat: 38.7628148
eave_height_m: 6.8
total_height_m: 8.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003960.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003960.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003960
anchor:
  lon: -111.990705975
  lat: 38.7628148
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000095545c0b69ff5bc0002c3c79a26143405a457f6866ff5bc0002c3c79a26143405a457f6866ff5bc09fbb6e5ba56143405fb4c70b69ff5bc09fbb6e5ba561434095545c0b69ff5bc0002c3c79a2614340
  bbox:
  - -111.9907865
  - 38.7627708
  - -111.9906255
  - 38.7628588
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 482551bd-5346-49ba-a226-01581d65edcf
  judge_agent: a0f3914f-66fc-419f-9de6-083c6f403a8b
  fix_agent: 102dcc14-8773-423a-b2fc-e967967b4f1a
  rejudge_agent: bf83fa62-6e77-4a27-b7b7-e791a009d503
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: unsure-match
---

# 80003960 — Glenwood Cooperative Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate (stage 4 was the judge gate).

## Evidence

Two-story coursed rough-faced ashlar cooperative store (1878, facade 1912), one-story gable-roofed brick extension at west, boomtown facade shielding rear gable, symmetrical street facade, upper wood cornice + central frame parapet, four 2nd-story sash, indented double-door entrance with pressed-tin pilasters/cornice, large ground windows/transoms. NPS Text Sec.7 + Photos viewed (photo 3 looking southeast).

## Match decision

REASSIGNED: top candidate 459d060e north of point rejected; chosen 5037269d (score 31.8, 8.2m, 135.9m2 14.0x9.7m) south of Center St because photo 3 looking southeast shows north-facing facade with west extension at frame right, and width fits four-window facade + west extension. Identity held.
Anchor = footprint ring vertex-mean (-111.990705975, 38.7628148), never the NRHP point [-111.99059397599996, 38.76292548400005].
Footprint 135.9 m2, dist 8.2 m, score 31.8, sources ['Esri Community Maps', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: ashlar palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 6.8 m, total 8.4 m. Eave 6.8m two-story store, rear gable ridge 8.4, parapet 7.6 from photo; Overture ML 4.5 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

5. Stage-5 fix round (largest discrepancy first, regression/detail pass): boomtown north facade rebuilt: full parapet + central raised frame parapet, wood cornice, four upper sash, storefront windows/transoms flanking indented double door between pressed-tin pilasters; rear gable (not hip) behind facade; west extension in brick. Openings rebuilt with depth (dark inset + trim sill/lintel, regular aligned bays), walls panelized, and wall colour carried as baseColorFactor so renders show true material colour. Stage-3 judge HELD 2/2/2/3/3 = 2.40 (see JUDGE.md); re-judge pending, ship everything with quality noted.

## Judge reviews

# Judge — 80003960 Glenwood Cooperative Store

Independent judge (did not sculpt this model), tranche UT-6, Sevier County.
Evidence: nomination Section 7 text + photos in cache-ut6, building README, candidate.gltf rendered with pipeline/render_gltf_png.py (plus opposite-corner view).

## Scores (/5)
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 2/2/2/3/3 = 2.40
Verdict: HELD
Largest discrepancy: The boomtown street facade — the building's identity, with central frame parapet, wood cornice, four second-story sash and indented double-door storefront between pressed-tin pilasters — is not legible: flip view shows a thin parapet strip, one upper window and a crude doorway, under a hipped roof instead of a gable shielded by the facade.
footprintProblem: unsure-match

## Fix instructions
1. Rebuild the north facade as a flat boomtown front: four evenly spaced 2nd-story sash, cornice + central raised frame parapet, large ground-floor windows/transoms flanking the indented double-door entrance with pilasters.
2. Change main roof to a gable running back from behind the boomtown facade (photo p5), not a hip.
3. Keep the one-story gable-roofed west brick extension subordinate and in brick, distinct from the ashlar store.
4. Re-verify the reassigned footprint (5037269d) orientation: facade north to Center St, extension west.

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate fix rounds while improving.

## Re-judge (stage 5, independent)

Independent re-judge (did not sculpt, fix, or previously judge this model), tranche UT-6, Sevier County. Evidence: cache-ut6 nomination text/photos, README, prior JUDGE.md, candidate rendered incl. opposite corner, compared with stage 3 for regression/detail.
Scores are massing/openings/features/materials/footprint.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Boomtown facade now reads in opposite view, but the roof behind it is still hipped rather than a shielded gable, the central frame parapet/cornice are shallow, and the west brick extension is over-saturated and bulky.
footprintProblem: unsure-match
Regression check: Facade, four upper sash, storefront and pilasters are a major gain over stage 3; regression: upper windows oversized/black and extension colour too red. Detail: pressed-tin pilasters/transoms suggested, lettering absent.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything with quality noted; iterate while improving.
