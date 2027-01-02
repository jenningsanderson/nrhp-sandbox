---
nrhp_ref: '90001802'
name: McElroy, John Wesley, House
state: north-carolina
county: yancey
city: Burnsville
address: 11 Academy St.
gers_id: 983db2d8-dcef-4d0c-92ad-43640ce5da51
overture_version: 1
status: finished
held_reason: null
lon: -82.30137993846155
lat: 35.91778798461539
eave_height_m: 6.3
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001802.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001802.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001802
  substitute_text: https://files.nc.gov/historic-preservation/nr/YC0004.pdf
sculpt: sculpt.py
anchor:
  lon: -82.30137993846155
  lat: 35.91778798461539
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e00000052eba28d489354c0c2a1b77878f5414076374f75489354c0091a33897af541408d8d8a49499354c00f4d34a37af5414016e75e16499354c095664ef27ef541409fc7cd154a9354c0181758117ff54140758d3b4a4a9354c0cd8bb8a57af54140bc6713164b9354c03effe2be7af541406e9cb92c4b9354c04bb3d4d578f54140108013654a9354c06fff80bd78f54140aa5be26d4a9354c0751e15ff77f541409f82b2df499354c0406777ed77f541406f5dd669499354c05dae34df77f541406941de61499354c0c8d4b89278f5414052eba28d489354c0c2a1b77878f54140
  bbox:
  - -82.3014633
  - 35.9177207
  - -82.3012975
  - 35.9179403
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: eee055a9-52b5-49d8-8f2e-0799cff3e267 ncE
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: 54bfc7ea-965b-4f53-8d69-8676377926ca F2
  rejudge_agent: 37b9b51a-47dd-486c-a4d7-53647e27f81f RJ independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90001802 — McElroy, John Wesley, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate; stage 4 is the judge gate).
Status held: independent judge scores 3/3.5/3.5/4/2.5 = 3.3 HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://files.nc.gov/historic-preservation/nr/YC0004.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

c.1845 two-story gable-roofed vernacular Federal/Greek Revival, single-pile main block three-bay facing south, central wide 4-panel door with transom/sidelights, small two-story flat-roofed one-bay entry porch on plain box posts (mid-20c reconstruction), 2/2 windows flanking with shutters; white lapped weatherboard, brick step-shouldered chimneys on each gable end (painted white; brick in photos), 6/6 gable windows; two-story three-bay rear ell north forming T, one-story gable kitchen wing beyond ell gable, metal roof (galvanized 5-V / standing seam), brick/stone foundation. Front = south (-v).

## Match decision

Chosen GERS `983db2d8-dcef-4d0c-92ad-43640ce5da51` v1, score 43.5, dist 13.6 m,
area 193.2 m², candidate name 'McElroy House', sources OpenStreetMap.
score 43.5, dist 13.6m, area 193.2m2, named 'McElroy House', margin 17.5 over Chamber of Commerce candidate at similar distance (14.0m) - name convergence decides; identity good, close-2nd flagged.
Anchor = footprint ring vertex-mean (-82.30137993846155, 35.91778798461539), never the NRHP point
([-82.30147048199996, 35.91760972000003]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.9×24.0 m frame (u at 0°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.
5. Judge fix (largest discrepancy only): single-pile main block modelled 9.5m deep x 14.9m wide; main+ell+kitchen plan ~232m2 overshoots 193.2m2 T footprint (wrong-shape). Fix: main block reduced to single-pile 14.8 x 6.7m (v-4.6..2.1, footprint south bar), plan main+ell+kitchen ~190m2 vs 193.2m2 footprint; entry porch moved into the footprint south protrusion (v-7.3..-4.6) on plain box posts; gable chimneys recentred; removed undocumented ell-gable chimney. Regression check vs stage-3: no other massing/openings changed except as stated; undocumented additions flagged by the judge removed where listed.

Main eave 6.3m, ridge 9.1m inferred from documented two stories + gable; Overture height 14.0 implausible, not used. Palette WALL=[0.93, 0.91, 0.86, 1] ROOF=[0.48, 0.5, 0.52, 1] ACCENT=[0.52, 0.34, 0.28, 1],
texture clapboard. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 90001802 (independent judge J3)

Scores: 3/3.5/3.5/4/2.5 = 3.3
Verdict: HELD
Largest discrepancy: single-pile main block modelled 9.5 m deep and 14.9 m wide, so main+ell+kitchen plan (~232 m2) overshoots the 193.2 m2 T footprint
footprintProblem: wrong-shape

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: two-story gable main block, two-story rear ell forming T and one-story kitchen wing beyond are the documented composition, but proportions are inflated and ell is offset; entry porch is two flat decks on full-height columns rather than a small two-story flat-roofed one-bay porch. Openings: three-bay south front with central door and flanking 2/2 windows, 6/6 gable windows implied by side windows; transom/sidelights/shutters not legible. Features: step-shouldered gable-end chimneys present (plain stacks), plus an undocumented ell-gable chimney. Materials: white lapped weatherboard, galvanized metal roof and brick/stone foundation are documented and well matched — strongest category. Footprint: named match with close second flagged; geometry, not identity, is the fit problem.

## Regression / detail check

Regression/detail: window rhythm regular, no overlapping shapes; silhouette chimneys at both gable ends correct (not finials), no dormers/signage invented. Fix is plan proportions within the T polygon.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (substitute nomination Section 7; NPS PDFs not digitized, no photos). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3.5/3.5/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Gable-end chimneys are plain stacks rather than step-shouldered, transom/sidelights/shutters are not legible, and the rear ell is offset east of centre in the T.
footprintProblem: none

Critique: Stage-3 largest discrepancy is fixed: main block reduced to single-pile 14.8x6.7 m on the footprint south bar, plan main+ell+kitchen ~190 m2 against the 193.2 m2 T footprint, entry porch moved into the footprint south protrusion as a small two-storey flat-roofed one-bay porch on plain box posts, gable chimneys recentred and undocumented ell-gable chimney removed. Three-bay south front with central door, two-storey rear ell forming the T and one-storey kitchen wing retained; white weatherboard, galvanized metal roof and brick/stone foundation remain the strongest category. Named match ('McElroy House', score 43.5, close second flagged) now fits the polygon in shape as well as identity.
Regression vs stage-3: no regression — window rhythm regular/non-overlapping, both gable-end chimneys retained (not finials), no dormers/signage invented.
