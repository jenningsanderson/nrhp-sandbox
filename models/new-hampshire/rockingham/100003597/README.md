---
nrhp_ref: 100003597
name: Scamman Farm
state: new-hampshire
county: rockingham
city: Stratham
address: 69 Portsmouth Ave.
gers_id: aad26bad-1491-42b8-828d-007570dad8fb
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (rockingham-1): reassigned 468m2 merged farmhouse+ell+back-house
  footprint at 69 Portsmouth Ave, identity_held reassignment; verify identity before
  footprint fit can pass (JUDGE, mean 3.20 HELD)'
lon: -70.919079908
lat: 43.009681469
eave_height_m: 7.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003597
sculpt: sculpt.py
anchor:
  lon: -70.919079908
  lat: 43.009681469
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000095be6b2bd1ba51c0c8cd70033e8145406b984638d2ba51c051df8d603e8145403554d680d2ba51c0929ad1ea3f8145409f2c6b51d5ba51c00fa848cf3e814540bd5c1f31d5ba51c0f87f1f1f3e814540571badb4d6ba51c0284c73863d814540d4f7753bd6ba51c02f151bf33a8145403bb885f8d1ba51c0467fc39f3c814540843f0d29d0ba51c0cf4e61003c814540b924bd5ed0ba51c095f430b43a81454031d4bc3eceba51c0595249f83981454014a7a498cdba51c08d11e4fb3d8145403c7606fcd0ba51c01b3c5d273f81454095be6b2bd1ba51c0c8cd70033e814540
  bbox:
  - -70.9193546
  - 43.0095816
  - -70.9187986
  - 43.0097631
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (rockingham-1): reassigned 468m2 merged
    farmhouse+ell+back-house footprint at 69 Portsmouth Ave, identity_held reassignment;
    verify identity before footprint fit can pass (JUDGE, mean 3.20 HELD)'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003597 — Scamman Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

Text+photos in Text PDF (Photos PDF placeholder): ca.1836 Greek Revival 2.5-story 5-bay gable-front big house, lower 2.5-story rear ell 22x30ft, long 1-story back house west at 45deg connector, white clapboard dark shutters, corner pilasters/entablature, center entry sidelights+transom, paired facade windows, gable pair, side porches/additions, 3 brick chimneys, asphalt roof (ell slate N slope). Sketch map: farmhouse nearest road east, barns west/NW (not modelled).

Mapillary: see evidence above; imagery CC BY-SA 4.0 with creator named where used, otherwise not used / none found.

## Match decision

REJECTED tranche candidates 7581e2d2/90dd024c/c04b35ff/f7347316 294-327m north of offset NPS polygon point - a different building cluster, no name/address convergence. Reassigned aad26bad from state Overture file at 69 Portsmouth Ave west side: east lobe nearest road, 468m2 merged outline spanning farmhouse+ell+back house westward per sketch map; barns/outbuildings separate footprints south/north, not modelled. identity_held merged.
Chosen GERS `aad26bad-1491-42b8-828d-007570dad8fb` v2, identity: assumptive identity_held: merged connected farmhouse complex footprint reassigned from state Overture file.
Anchor = footprint ring vertex-mean (-70.919079908, 43.009681469), never the NRHP point [-70.92579579578015, 43.00956520242948].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on u axis -6.5° from east, roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/steps, dormers/pinnacles as documented; lettering not modelled.

Heights eave 7.0 m / total 9.6 m from nomination/web form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow documented rhythm.

## Stage 5 fix

5. Identity remains assumptive/identity_held merged complex — verification still owed. Back house now reached by a 45-degree connector prism and offset south (was collinear), with windows on both long faces, connector and west gable; chimneys brick-red accent (was dark green), windows/shutters roof-dark, dark shutters flanking all facade windows both floors, corner pilasters added, side porches given columns and rails (were plain shed boxes).

## Judge reviews

# Judge review — 100003597 Scamman Farm
Judge agent: 30ed97ee-0195-41e3-abd5-bd66e1e0d86e (separate judge)
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Merged 468 m2 farmhouse+ell+back-house footprint with identity_held reassignment; verify identity and angle the back house at its documented 45-degree connector instead of collinear.
footprintProblem: merged
East gable-front big house with 5-bay facade, gable pair, center entry and lower rear ell follows the sketch map (house nearest road, barns excluded).
Long 1-story back house extends west as documented, with regular window rhythm.
But the footprint is a merged complex outline and the match was reassigned after rejecting the tranche candidates, so footprint fit cannot pass without verification.
Chimneys render dark green instead of brick, shutters/pilasters are absent, and side porches are plain shed boxes.

## Re-judge after stage 5
Re-judge scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Merged 468 m2 farmhouse+ell+back-house footprint with identity_held reassignment; verify identity before footprint fit can pass.
footprintProblem: merged
Back house now reached by a 45-degree connector and offset south as documented, with windows on both long faces; brick chimneys, dark shutters, corner pilasters and porch columns/rails added.
Minor regression: shutters in the same dark tone as glass widen the facade windows, and the connector cap reads flat.
Improvement vs prior 2.80, but merged/assumptive identity keeps it held.
