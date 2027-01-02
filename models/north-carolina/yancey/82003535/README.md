---
nrhp_ref: '82003535'
name: Nu-Wray Inn
state: north-carolina
county: yancey
city: Burnsville
address: Off US 19E
gers_id: 700995dc-a02b-4d89-bea5-155a31002545
overture_version: 1
status: finished
held_reason: null
lon: -82.29943573333334
lat: 35.916677775000004
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003535.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003535.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003535
  substitute_text: https://files.nc.gov/historic-preservation/nr/YC0002.pdf
sculpt: sculpt.py
anchor:
  lon: -82.29943573333334
  lat: 35.916677775000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b60e0ef6269354c021d73cfd56f5414010e445cb269354c0728170aa5af541403dafc2772c9354c0602aec585bf54140cbdcd7dc2c9354c0acfa01b452f54140a34ff5752a9354c0821f306a52f5414014950d6b2a9354c046a5225f53f54140d92038d3299354c07c2eae4c53f54140f767f5c4299354c04010c58954f5414026d2ec702a9354c0c9c5bd9e54f54140cdb799652a9354c0f286ea9c55f541401481a092299354c08113c08355f541408ccba77d299354c09eb0694a57f54140b60e0ef6269354c021d73cfd56f54140
  bbox:
  - -82.2996132
  - 35.9165776
  - -82.2992428
  - 35.9168502
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: 54bfc7ea-965b-4f53-8d69-8676377926ca F2
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003535 — Nu-Wray Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate; stage 4 is the judge gate).
Status held: independent judge scores 3.5/3.5/3/3.5/3 = 3.3 HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://files.nc.gov/historic-preservation/nr/YC0002.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

Rambling frame inn, long 2.5-story L-shaped, principal ten-bay north facade facing Town Green, eight-bay rear ell extending south; monumental gable portico on pairs of massive brick piers centered on north facade; one-story shed porch with turned posts full width of facade, balustrade on lower porch roof, fanlight over entrance, shutters; projecting three-story gable-roof bay on one side of facade; Colonial Revival details ca.1915-17 over ca.1833/ca.1870 fabric. Front = north (+v); ell modeled on west-south per footprint.

## Match decision

Chosen GERS `700995dc-a02b-4d89-bea5-155a31002545` v1, score 44.7, dist 14.7 m,
area 651.8 m², candidate name 'Nu Wray', sources OpenStreetMap.
score 44.7, dist 14.7m, area 651.8m2, named 'Nu Wray', margin 24.7 over Chase-Coletta footprint; identity strong.
Anchor = footprint ring vertex-mean (-82.29943573333334, 35.916677775000004), never the NRHP point
([-82.29918186999998, 35.91659778600007]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.4×30.1 m frame (u at 2°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.
5. Judge fix (largest discrepancy only): monumental portico floating gable on two brick piers with no pediment/entablature; two north dormers + both chimneys undocumented. Fix: added front+side entablature beams tying pier tops to the portico gable, explicit pediment face, and rear pair of brick piers (documented pairs); removed undocumented dormers and chimneys. Ell bay count (6/side vs documented eight-bay ell) left for a later round — largest discrepancy only. Regression check vs stage-3: no other massing/openings changed except as stated; undocumented additions flagged by the judge removed where listed.

Eave 8.0m, ridge 11.2m inferred from documented 2.5 stories + finished attic; Overture height 20.0 implausible, not used. Palette WALL=[0.9, 0.87, 0.8, 1] ROOF=[0.34, 0.35, 0.37, 1] ACCENT=[0.45, 0.3, 0.24, 1],
texture clapboard. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 82003535 (independent judge J3)

Scores: 3.5/3.5/3/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: monumental portico is a floating gable roof on two brick piers with no pediment/entablature wall, and two north dormers plus both chimneys are undocumented additions
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: long 2.5-story L with ten-bay north facade, south ell and projecting three-story gable bay captures the rambling inn; main block 14 m deep and ell 13.2 m wide are heavy, ell placed west per footprint. Openings: ten-bay facade two stories correct, but ell shows 6 bays/side against documented eight-bay ell, and shutters/fanlight are not legible. Features: full-width shed porch, turned posts, balustrade on porch roof and massive brick piers present; portico lacks its pediment face so the centrepiece does not read. Materials: white clapboard/grey roof/brick accent plausible for frame inn, colours inferred (text only). Footprint: named match, L plan broadly follows polygon; porch/portico/bay project beyond it.

## Regression / detail check

Regression/detail: facade rhythm regular and correct; detail pass fails on invented dormers/chimneys (silhouette additions without evidence) — remove or document. No signage; portico pediment is the identity detail to build, not more windows.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (substitute nomination Section 7; NPS PDFs not digitized, no photos). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Ell still shows 6 bays/side against the documented eight-bay rear ell, main/ell blocks remain heavy, and shutters/fanlight are not legible.
footprintProblem: none

Critique: Stage-3 largest discrepancy is fixed: monumental portico now has front/side entablature beams tying the pier tops to the gable, an explicit pediment face, and the documented rear pair of massive brick piers; undocumented north dormers and both chimneys removed (visible in stage-5 vs stage-3 render). Long 2.5-storey L, ten-bay north facade, full-width shed porch with turned posts, balustrade on porch roof and projecting three-storey gable bay retained. White clapboard/grey roof/brick accent plausible, colours inferred. Named footprint match (score 44.7, 'Nu Wray') with porch/portico/bay projecting beyond the polygon keeps footprint fit at 3.
Regression vs stage-3: no regression — facade rhythm regular, no other massing/openings changed; invented dormers/chimneys gone, no signage or spire/statue confusion.
