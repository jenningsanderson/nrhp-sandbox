---
nrhp_ref: '93000580'
name: Big John Hart House
state: mississippi
county: yazoo
city: Yazoo City
address: Castle Chapel Rd., SE of Yazoo City
gers_id: 6f1ac0db-1a36-460f-beb3-c5e525b32bf6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.36858673
lat: 32.75545423
eave_height_m: 4.7
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000580.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000580.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000580
sculpt: sculpt.py
anchor:
  lon: -90.36858673
  lat: 32.75545423
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cab040aa979756c01d42f053b0604040ad1397e3959756c065220093af604040efc0a508959756c06e8ac745b560404041e43e83979756c00ec40d53b6604040419c8713989756c05de38e92b26040400c16985f979756c075c93846b2604040cab040aa979756c01d42f053b0604040
  bbox:
  - -90.368657
  - 32.7553581
  - -90.3684713
  - 32.7555641
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000580 — Big John Hart House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1.5-story frame Greek Revival planter's cottage moved 1991, weatherboard, gabled tin roof, outside-end rebuilt brick chimneys, north facade one-story gallery recessed under roof on brick piers/molded box columns, five-bay facade, wide centre double doors with seven-light transom/sidelights, 9/6 sash (kitchen/upstairs 6/6), ell and screened rear gallery added after move.

## Match decision

Chosen GERS `6f1ac0db-1a36-460f-beb3-c5e525b32bf6` v4, score 16.3, dist 23.7 m,
area 262.7 m², sources Microsoft ML Buildings. Nearest footprint, score 16.3, dist 23.7m, 262.7m2, 20.0x14.5m; next building 50m away. Assumptive nearest flagged.
Anchor = footprint ring vertex-mean (-90.36858673, 32.75545423), never the NRHP point
(-90.36849286099994, 32.75575532800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.5×20 m frame (u at 0°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.7 m / total 7.6 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 16.3). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Undocumented front dormers removed; flat gallery slab removed so the gallery reads recessed under the main roof slope on molded box columns with capitals; seven-light transom and sidelights added; screened rear gallery given screen slats/rails. Regression/detail: invented-dormer regression taken back out, five-bay rhythm retained. Identity still assumptive — flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Hart, Big John, House (93000580)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Two front dormers are modelled without support in the evidence summary/photos, a detail invention on a plain gabled cottage; gallery roof is a flat slab.

## Evidence comparison

1.5-story frame Greek Revival cottage moved 1991, gabled tin roof, end chimneys, recessed gallery on box columns, five bays, rear ell/gallery; model matches massing, columns, chimneys and palette; identity assumptive.

## Specific fix instructions

1. Remove dormers unless nomination/photos document them.
2. Pitch gallery roof into main slope; add seven-light transom/sidelights and screened rear gallery read.

## Regression / detail pass

Invented dormers are exactly the regression/detail-pass failure to avoid.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Undocumented front dormers correctly removed (invention regression taken out), flat gallery slab removed, seven-light transom/sidelights and screened rear gallery added; five-bay rhythm retained, tin-roof palette right. Identity assumptive (score 16.3) and character detail still thin.

Scores (footprint/massing/openings/materials/detail): 3/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Gallery recessed under the roof still reads weakly and the gable roof dominates the cottage mass.
footprintProblem: assumptive
