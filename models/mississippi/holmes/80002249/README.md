---
nrhp_ref: '80002249'
name: Mollie Clark House
state: mississippi
county: holmes
city: Pickens
address: 2221 Yazoo St.
gers_id: 3d960bbe-89c1-48db-955d-bfb020788711
overture_version: 4
status: finished
held_reason: null
lon: -89.97568557
lat: 32.884677
eave_height_m: 7.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002249.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002249.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002249
sculpt: sculpt.py
anchor:
  lon: -89.97568557
  lat: 32.884677
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000037a38bf2717e56c0e8c479933a71404061fa5e43707e56c0adf47fb33971404020e05a376f7e56c0f71dc3633f7140402b0f779a717e56c0bbffd9a040714040aed689cb717e56c06ec4ee963f714040d14dac9d727e56c0030efc0340714040cb733392737e56c0ac6411d43a7140407276210c727e56c08f09e7093a71404037a38bf2717e56c0e8c479933a714040
  bbox:
  - -89.9758039
  - 32.8845734
  - -89.9755381
  - 32.8847848
publishable: true
footprint_problem: too-big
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

# 80002249 — Mollie Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Ca.1909 two-story frame Colonial Revival facing north, multi-gable hipped roof, four interior chimneys, molded cornice/frieze, 1/1 sash, one-story kitchen ell east, rear double gallery, three-bay north facade with one-story gallery on ten Ionic columns and full two-story pedimented portico on paired fluted Corinthian columns, double-leaf glazed doors with leaded transom/sidelights, second-story door above.

## Match decision

Chosen GERS `3d960bbe-89c1-48db-955d-bfb020788711` v4, score 26.5, dist 13.5 m,
area 385.8 m², sources Microsoft ML Buildings. Nearest footprint, score 26.5, dist 13.5m, 385.8m2, 22.2x19.1m; size fits house with galleries/ell. Assumptive (score below 34) flagged.
Anchor = footprint ring vertex-mean (-89.97568557, 32.884677), never the NRHP point
(-89.97539287299998, 32.88473798700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.1×22.2 m frame (u at 0°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.4 m / total 10.8 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 26.5). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Pyramid cap replaced by a true triangular pediment on paired Corinthian columns with capitals/bases at documented scale, balcony rail completed around the sides, leaded sidelights/transom and molded frieze added, and the rear double gallery built with floors, shed roof, columns and both-level rails. Regression/detail: three-bay opening rhythm retained, pediment silhouette corrected. Merged/assumptive footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Clark, Mollie, House (80002249)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
footprintProblem: merged

Largest discrepancy: Two-story pedimented portico is a pyramid cap on thin posts; paired fluted Corinthian columns, leaded transom/sidelights and rear double gallery do not read.

## Evidence comparison

Ca.1909 two-story frame Colonial Revival, multi-gable hip, four chimneys, ten-Ionic-column gallery, kitchen ell; model has hip, chimneys, gallery columns, portico mass and ell, white wood palette right; footprint includes galleries/ell.

## Specific fix instructions

1. Build true triangular pediment, paired columns and balcony rail at documented scale.
2. Add rear double gallery and molded cornice/frieze; verify gallery-inclusive footprint.

## Regression / detail pass

Openings regular; pediment-as-pyramid is the silhouette detail error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

True triangular pediment on paired Corinthian columns replaces the pyramid cap (silhouette corrected, no spire/statue-type confusion), balcony rail completed, leaded sidelights/transom, molded frieze and rear double gallery built. Three-bay rhythm regular; white frame palette correct.

Scores (footprint/massing/openings/materials/detail): 3/4/3/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/4/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Footprint is gallery/ell-inclusive and identity assumptive (score 26.5), though size fits.
footprintProblem: merged
