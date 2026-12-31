---
nrhp_ref: 73000170
name: Hart, Phoebe, House
state: new-hampshire
county: rockingham
city: Portsmouth
address: The Hill (404 The Hill)
gers_id: 1f8e4f79-7c11-4850-9a87-9b7b618a7af5
overture_version: 2
status: held
lon: -70.7602759
lat: 43.07852192857143
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000170.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000170.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000170
sculpt: sculpt.py
anchor:
  lon: -70.7602759
  lat: 43.07852192857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000f7f763a4a8b051c010069e7b0f8a45403e59d6a2aab051c0d63bdc0e0d8a4540e516a9e6a8b051c02541b8020a8a45404b2a093fa7b051c01ec0c7050c8a454039bc7bdba7b051c0d036ed180d8a45408d47a984a7b051c011829f820d8a454098adabb8a7b051c0db5438dd0d8a4540f7f763a4a8b051c010069e7b0f8a4540
  bbox:
  - -70.7604148
  - 43.0784305
  - -70.7602079
  - 43.0785975
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-4 Hill assumptive): assumptive Hill-cluster
  identity in 160m2 footprint on generic shared NRHP point, rear ell footprint-inferred
  not nomination-documented; verify identity (JUDGE, mean 3.40 HELD)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-4 Hill assumptive): assumptive
    Hill-cluster identity in 160m2 footprint on generic shared NRHP point, rear ell
    footprint-inferred not nomination-documented; verify identity (JUDGE, mean 3.40
    HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000170 — Hart, Phoebe, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Evidence: NPS Text Section 7 + Photos viewed. c.1808-10 two-story house, rear chimneys on one length, early Federal doorway pediment/fanlight/attached columns middle of front facade, originally gable end to Deer St. Photo: light clapboard, side-gable roof, long 5-bay front door center-left, gable end 2 bays + attic window, 2 rear chimneys.

## Match decision

MATCH assumptive identity_held: generic NRHP point; REJECTED dea37a15 Moffatt-Ladd House (named other, 177m) and fbb0de7f 430m2 north across Deer. Chosen 1f8e4f79 160m2 (county pool, Beck candidates) center of Hill cluster behind/south of Sherburne footprint per published relative location, Overture height 7.94m matches gable total; area likely includes ell/merged edge, flagged. Chosen GERS `1f8e4f79-7c11-4850-9a87-9b7b618a7af5` v2, score 30.0, dist 10.0 m, area 160.2 m².
Anchor = footprint ring vertex-mean (-70.7602759, 43.07852192857143), never the NRHP point [-70.76089004899995, 43.07896940400008].

## Model / stages / heights

1. Massing: footprint-rooted blocks/roof form per nomination and photo.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, portico/steps/pilasters as documented; lettering not modelled.
5. Fix round addressing judge's largest discrepancy: identity remains assumptive/held (cannot be verified in geometry); rear ell (footprint-inferred, not nomination) lowered/subordinated and fenestrated, invented rear rhythm sparsified, fanlight differentiated with pediment, foundation darkened to photo tone, both gable ends regular 2-bay + attic. Awaiting re-judge.

Eave 5.6/total 8.0m from 2-story gable photo proportion; Overture height 7.94m corroborates total. Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 73000170 Hart, Phoebe, House
Judge agent: 8d8509b8-1e22-41e1-b76a-0cba05060e6f
Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Verify the assumptive Hill-cluster identity; the rear ell is inferred from a merged footprint, not the nomination
footprintProblem: unsure-match
Two-story side-gable block, long front with door center-left, gable-end 2 bays plus attic window and two rear chimneys match the photo.
Front window spacing (gap at center bay) is plausible but unverified; rear elevation rhythm is invented.
Early Federal pediment/fanlight/attached-column doorway is a slab with columns; fanlight not differentiated.
Light clapboard and brick chimneys are right; foundation band is brick-red vs the photo's dark foundation.
Match is assumptive (generic point, relative location, height corroboration) and footprint likely includes ell/merged edge.

## Re-judge after stage 5
Re-judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Verify the assumptive Hill-cluster identity; rear ell is footprint-inferred, not nomination-documented
footprintProblem: unsure-match
Lowered/subordinated fenestrated rear ell, sparser rear rhythm, differentiated fanlight with pediment, dark foundation and regular 2-bay-plus-attic gable ends are honest improvements; front door center-left matches the photo.
Improvement vs prior mean 3.00; regression check: no new irregularity, though fanlight arch slightly overlaps the upper center window and the pediment is a pyramid slab.
Held below the bar because identity/ell remain inferred and front spacing is unverified, capping massing and footprint fit.
