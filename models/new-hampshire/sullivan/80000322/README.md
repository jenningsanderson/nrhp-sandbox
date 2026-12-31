---
nrhp_ref: 80000322
name: Protectworth Tavern
state: new-hampshire
county: sullivan
city: Springfield
address: NH 4A
gers_id: e7f5a729-2347-405b-a164-df7fd2e15a4f
overture_version: 4
status: finished
lon: -72.03352861666666
lat: 43.51062986666667
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000322
sculpt: sculpt.py
anchor:
  lon: -72.03352861666666
  lat: 43.51062986666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f3d36eaa240252c0b51a12f758c1454005fde0d7230252c031ac87d459c145400b2aaa7e250252c012876c205dc1454034362a26250252c09b98897d5dc1454016bebed6250252c0cae8dbdd5ec1454010296101270252c0c44549a35dc14540f3d36eaa240252c0b51a12f758c14540
  bbox:
  - -72.0336307
  - 43.5105275
  - -72.0334377
  - 43.5107076
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 1e897fb9-cf34-4ff7-bda3-e7da043dc180
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000322 — Protectworth Tavern

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

2.5-story late Georgian/early Federal wood-frame clapboard, 5-bay (2-1-2) symmetrical facade, central door with 4-light transom and flared surround, paired 9/6 sash; ridge parallel facade; SE 2-bay gable end with secondary door and two offset 6/6 attic windows; two chimney stacks forward of ridge; NW 1-story garage, gable following main pitch, two 9/6 windows in front. Photo 1 viewed: dark clapboard, steep gable, tall sash.

## Match decision

Chosen GERS `e7f5a729-2347-405b-a164-df7fd2e15a4f` v4, score 25.7, dist 14.3 m,
area 109.2 m², sources Microsoft ML Buildings. assumptive identity_held: nearest 14.3m, score 25.7, elongated 109.2m2 ML footprint consistent with 5-bay house + NW 1-story garage on NH 4A; no name/address convergence in candidate data, flag identity_held. Rejected 36.6m/152.9m2 and 41.5m/232.9m2 neighbours as farther with no convergence.
Anchor = footprint ring vertex-mean (-72.03352861666666, 43.51062986666667), never the NRHP point
(-72.03360234499996, 43.510428114000035).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.6×7.1 m frame (u at -54.0°),
   blocks/roofs per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, tablets/plaques as
   documented; lettering not modelled.

Heights eave 5.6 m / total 9.2 m. Eave 5.6m/total 9.2m from 2.5-story form + steep gable in Photo 1; Overture height 2.7m rejected as ML fragment height.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (stage-5, after HELD judge verdict): moved the garage's two 9/6 windows onto the garage front plane (v=-3.2, recessed) instead of the main front line; strengthened trim contrast with white corner boards and entrance pilasters; chimneys now brick-brown and slightly smaller. Bay regularity checked.

## Judge reviews

# Judge review — 80000322 Protectworth Tavern
Judge agent: separate judge (b78140e8-ed1c-4216-9836-0eddd6b5b573)
Scores (massing/openings/features/materials/footprint):
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Put the garage's two 9/6 windows on the garage front plane, not approximated on the main front line.
footprintProblem: unsure-match

5-bay 2-1-2 facade with paired sash, central door with transom/flared surround, steep gable and two chimneys forward of ridge match nomination/photo.
SE gable end two bays plus offset attic pair and secondary door are present; NW one-storey garage follows main pitch.
Dark clapboard is right but trim contrast is weak; garage window placement is fudged.
Elongated ML footprint consistent with house+garage; no name/address convergence.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Elongated footprint identity unconfirmed (no name/address convergence); massing still fills ML outline.
footprintProblem: unsure-match
Garage 9/6 windows now on recessed garage front plane; white corner boards/pilasters strengthen trim; chimneys brick-brown and smaller.
5-bay 2-1-2 facade, paired sash and SE attic pair regular, no regression. Improvement 3.20→3.60.
