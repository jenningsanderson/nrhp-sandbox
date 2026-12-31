---
nrhp_ref: '100008163'
name: Bynum-Anderson House
state: mississippi
county: jones
city: Ellisville
address: 701 Holly St.
gers_id: 8d2e6803-65cf-4427-bc31-419c609b63e3
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; substitute-evidence identity flagged; nomination evidence incomplete
lon: -89.1868677
lat: 31.60147275
eave_height_m: 7.4
total_height_m: 9.8
materials:
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008163
  substitute_evidence: see Evidence section (labelled web sources; no NPS nomination
    PDF at standard path)
sculpt: sculpt.py
anchor:
  lon: -89.1868677
  lat: 31.60147275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ef7ac443f34b56c0d2e3f736fd993f40813ffcfcf74b56c0d8440b75fd993f40f29b1d04f84b56c0ff7a8505f7993f4060d7e54af34b56c0f91972c7f6993f40ef7ac443f34b56c0d2e3f736fd993f40
  bbox:
  - -89.1870127
  - 31.6014218
  - -89.1867227
  - 31.6015237
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; substitute-evidence identity flagged; nomination evidence
    incomplete
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008163 — Bynum-Anderson House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

SUBSTITUTE EVIDENCE (no NPS nomination PDF at standard path; labelled web sources): c.1875 Italianate two-story white frame house by John H. Bynum, low-pitched roofs, wide eaves with decorative brackets, paired windows/round arches, intricate jigsaw woodwork, double-tiered porches on three sides with haint-blue ceilings, 25 original double-hung windows, five brick chimneys, modern rear addition/sunroom, c.6000 sq ft. Sources: Mansion Global/Land and Farm listing for 701 E Holly St and Free News restoration article (URLs in README).

Substitute sources: https://www.mansionglobal.com/es/listings/10058398-701-e-holly-street-39437 ; https://www.landandfarm.com/api/documents/5966215337/historic-bynum-anderson-house-90342.pdf ; https://digitalmediaportaldart.edgeone.app/15661-preserving-history-in-ellisville-free-news.html

## Match decision

Chosen GERS `8d2e6803-65cf-4427-bc31-419c609b63e3` v4, score None, dist None m,
area 298.0 m², sources Microsoft ML Buildings. NRHP point has no Overture building within 218.5m and is rejected as locator error. Published coordinates 31.6018,-89.1872 and listing coordinates 31.601462,-89.188383 place house W of NRHP point; chosen 297.8m2 rectangle 27.3x10.9m matches listing latitude and c.6000 sq ft over two floors. 243m2 L-shaped house N rejected. Assumptive identity, substitute evidence flagged.
Anchor = footprint ring vertex-mean (-89.1868677, 31.60147275), never the NRHP point
(-89.18287599999996, 31.60161000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 27.3×10.9 m frame (u at 0°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.4 m / total 9.8 m from nomination/photo
proportion. Held/identity flags: assumptive identity; nomination PDF unavailable, substitute web evidence. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Double-tier porches rebuilt as floored tiers on three sides with pitched upper roofs, haint-blue ceiling only under the upper floor, thicker posts, lower railings with entry gap and dense upper/side railings, eave and porch brackets for the jigsaw woodwork; front windows paired round-arch; rear sunroom pulled inside the footprint. Regression/detail: regular arched rhythm retained. Identity still rests on substitute web evidence ~364 m from the NRHP locator — flagged, nomination still to obtain, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Bynum-Anderson House (100008163)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2
- Features: 2
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/2/2/4/2 = 2.60
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Double-tiered porches on three sides are blue-grey slabs on stilts with no brackets, jigsaw woodwork or paired round-arch windows; identity rests on substitute web evidence ~364 m from the NRHP locator.

## Evidence comparison

Substitute evidence only (no NPS PDF): c.1875 Italianate white frame, low roofs, wide bracketed eaves, five chimneys, 25 double-hung windows; model has white palette, chimneys and porch tiers in outline only.

## Specific fix instructions

1. Replace porch slabs with floored tiers, posts, railings and haint-blue ceilings only as documented.
2. Add eave brackets, paired/arched windows; obtain nomination/photos and verify footprint identity.

## Regression / detail pass

No regular-window regression; invented porch construction is the detail failure.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Double-tier porches on three sides now have floored tiers, pitched upper roofs, haint-blue ceiling only under the upper floor, railings, brackets and paired round-arch front windows; regular arched rhythm retained. Substitute-evidence identity is not genuinely resolved, so held despite the improved model.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity rests on substitute web evidence ~364 m from the NRHP locator; nomination/photos still not obtained.
footprintProblem: unsure-match
