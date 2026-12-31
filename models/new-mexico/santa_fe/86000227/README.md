---
nrhp_ref: '86000227'
name: Roybal, Ignacio, House
state: new-mexico
county: santa_fe
city: Jacona
address: CR 84 W of NM 4 and US 84/285
gers_id: b1245445-1dbd-43f1-b37d-44c0eebc56d6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.04176584
lat: 35.89085519
eave_height_m: 3.6
total_height_m: 4.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000227.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000227.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000227
sculpt: sculpt.py
anchor:
  lon: -106.04176584
  lat: 35.89085519
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000004ee90544ad825ac09081e1010af241400609f604ae825ac0425a63d009f24140007ad0a2ad825ac0270ba9ec05f241403149c043ac825ac0f1dd414706f24140baa29410ac825ac0f85e324404f241407f7676e8aa825ac0e078889004f24140deacc1fbaa825ac057d7fc5305f24140736f3436aa825ac0ce7d288705f24140a982f68faa825ac04979f71109f241408ad640a9ac825ac0c63eb78608f241403c0be7bfac825ac03dcb3d6e09f2414019326832ad825ac04fda0a5009f241404ee90544ad825ac09081e1010af24140
  bbox:
  - -106.0418713
  - 35.8907552
  - -106.0416389
  - 35.8909304
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e9be8b75-086b-42ac-ab6c-a287817346c0
  judge_agent: 696f6252-8bdd-412f-83d4-dec6f5e10dc1
  fix_agent: 105b80d8-cdd9-4d90-83ba-623cb178a594
  rejudge_agent: eb4125ef-ae89-4850-a918-242b3d39165e
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000227 — Roybal, Ignacio, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Ignacio Roybal House, Jacona Plaza SE corner, one-story flat-roofed adobe T-plan Spanish Colonial, mud plaster with straw, large canales below firewall, west portal on log posts/corbels sheltering kitchen/sala/study in tandem, rear portal, deep window/door reveals with pedimented Territorial lintels, numerous openings, low adobe wall, acequia/willows. Photos: thick adobe walls, portal, small pedimented windows, horno-like mass.
Nomination availability: Text and Photos PDFs both digitized, cached and read/viewed.

## Match decision

Chosen GERS `b1245445-1dbd-43f1-b37d-44c0eebc56d6` v4, score 37.4, dist 2.6 m,
area 243.2 m², sources Microsoft ML Buildings, Overture name None.
score 37.4 dist 2.6m 243m2 unnamed; T/stepped outline 20.2x18.4m fits T-plan adobe. Accepted, identity by proximity+form.
Anchor = footprint ring vertex-mean (-106.04176584, 35.89085519), never the NRHP point
(-106.04162456799997, 35.89085276700007).

## Model / stages / palette / heights

1. Massing: explicit blocks in footprint frame (u at -80.9°), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: portal/porch, vigas/canales, chimneys, towers/bands as documented; lettering not modelled.

Heights eave 3.6 m / total 4.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
footprint_problem and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (held, awaiting re-judge; no new scores)

West portal rebuilt with log posts, corbels and beam; pedimented Territorial lintels over west openings; large canales; rear portal added; low adobe front wall with arched gate; parapet bands on T-plan blocks.

## Stage 6 fix (candidate = rounds/stage-6.gltf)

T-plan stepped parapets, low wall connected with returns/cap/archways, pedimented regular openings, large canales, flat caps panelized, wall baseColorFactor. Panelized wall/roof planes and tiled flat caps so flat/parapet roofs and openings read regular on wall planes; wall material carries baseColorFactor (light pattern texture) like roof/trim/accent. FOOTPRINTS/anchor/GERS unchanged. No judge scores claimed.

## Judge reviews

# Independent judge — 86000227 Roybal, Ignacio, House (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`86000227-render.png`, 4 azimuths; combined sheet `86000227-sheet.jpg` in judge-nm12) against NPS nomination Section 7 text and Photos PDF photo sheet in cache-nm12 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in the building README (sculptor claims treated as unverified). Candidate is identical to rounds/stage-3.gltf (hash-checked).

Final scores: 2.5/2/2/3/3 = 2.50
Verdict: HELD
Largest discrepancy: T-plan adobe with west log-post portal and pedimented Territorial lintels reads as two plain pyramidal-cap blocks
footprintProblem: unnamed-tplan

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Mud plaster tone is plausible, but canales, deep reveals, rear portal, low wall and numerous openings are missing; several windows are triangular slivers.

## Regression check
Candidate equals stage-3; stage-3 refinement did not introduce a new regular-to-irregular window regression beyond the sparse/distorted openings already present, and no score-inflating complexity was found. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Silhouette details (towers/cupolas/dome, dormers, chimneys, porches/portales, vigas/canales, signage/ornament, crosses/finials) were checked separately against Section 7/photos; discrepancies are named above, with no statue-vs-spire substitution beyond those named.

<!-- coordinator-normalized footprintProblem (judge wrote: unnamed-tplan) -->
footprintProblem: merged

## Re-judge (stage 5)
West log-post portal, rear portal, pedimented lintels and low front wall added (az90/180); T-plan hinted, but pyramidal caps persist, low wall is a detached slab, openings triangular/sparse and canales not visible.
Re-judge scores: 2.5/2/3/3/3 = 2.70
Verdict: HELD
Largest discrepancy: T-plan adobe still two pyramidal-cap blocks with detached low wall
footprintProblem: merged

## Re-judge (stage 6)
T-plan hint, stepped parapets, both portals and connected low wall with archways read (az90/180); openings X-sharded, canales inconspicuous, detached cylinder unexplained. Candidate verified identical to rounds/stage-6.gltf (hash); 4-azimuth render with baseColorFactor x texture vs NPS photo sheet.
Re-judge scores: 3/2.5/3/3/3 = 2.90
Verdict: HELD
Largest discrepancy: openings/canales still illegible on the T-plan adobe
footprintProblem: merged
