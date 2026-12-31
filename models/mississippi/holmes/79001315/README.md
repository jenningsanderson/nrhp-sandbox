---
nrhp_ref: '79001315'
name: Tye House
state: mississippi
county: holmes
city: Pickens
address: 2440 N. 1st St.
gers_id: 79685cc5-bc57-4d97-ae19-6d902cb14eb6
overture_version: 4
status: finished
held_reason: null
lon: -89.97778227
lat: 32.88725418
eave_height_m: 6.9
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001315
sculpt: sculpt.py
anchor:
  lon: -89.97778227
  lat: 32.88725418
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000676d09af937e56c05519219793714040efeb1bf3957e56c03dbdad4f947140407d303a6a967e56c01b0de02d9071404044f98216927e56c058fdb6cc8e714040fdd6f3da917e56c0333509de90714040ae8f98ea937e56c07ae1ce8591714040676d09af937e56c05519219793714040
  bbox:
  - -89.9779306
  - 32.8871704
  - -89.9776523
  - 32.8873386
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79001315 — Tye House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story multi-gable frame residence, three-bay south facade, one-story hip-roof veranda on Tuscan columns wrapping facade and east elevation, shed porch north to flanking gable ell, projecting first-floor window bays on facade and east with paneled bases and bracketed cornices, art-glass sidelights/transom; photos show picturesque Queen Anne/Gothic-influenced weatherboard house with bay windows.

## Match decision

Chosen GERS `79685cc5-bc57-4d97-ae19-6d902cb14eb6` v4, score None, dist None m,
area 272.8 m², sources Microsoft ML Buildings. Nearest footprint 47.9m ESE, 272.8m2, 25.1x14.3m E-W; top-score candidates omitted it. 239.1m2 footprint 56.4m S and 428.9m2 72.6m N rejected as less consistent in size/position. Assumptive identity flagged (score below threshold, rural point offset).
Anchor = footprint ring vertex-mean (-89.97778227, 32.88725418), never the NRHP point
(-89.97841937199996, 32.88737058000004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.1×14.3 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.9 m / total 10.6 m from nomination/photo
proportion. Held/identity flags: assumptive identity (nearest 47.9m). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Cylindrical bays replaced by paneled-base projecting bays with bracketed cornices and hipped caps clear of the veranda roof; veranda pulled inside the footprint with floor, pitched roofs, Tuscan columns at photo scale and railings; art-glass sidelights/transom and the north shed porch added. Regression/detail: three-bay facade rhythm retained, picturesque gables unchanged. Identity still assumptive — flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Tye House (79001315)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Projecting first-floor bay windows are cylinders hidden under the veranda roof, and art-glass sidelights/transom and picturesque gable detail do not read.

## Evidence comparison

Two-story multi-gable frame house, three-bay south facade, hip veranda wrapping facade/east, gable ells; model matches multi-gable massing, veranda wrap, chimneys and weatherboard palette; identity assumptive.

## Specific fix instructions

1. Rebuild bays as paneled-base, bracketed-cornice projections clear of the veranda.
2. Add Tuscan veranda columns at photo scale, shed porch north, art-glass door read.

## Regression / detail pass

Bay rhythm regular; cylindrical bays are a shape-detail error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Paneled-base projecting bays with bracketed cornices clear of the veranda, Tuscan veranda columns at photo scale with railings, art-glass sidelights/transom and north shed porch added. Three-bay facade and picturesque multi-gable silhouette retained; windows regular, no silhouette confusion.

Scores (footprint/massing/openings/materials/detail): 3/4/3/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Identity remains assumptive (nearest footprint 47.9 m), though size/position are consistent.
footprintProblem: assumptive
