---
nrhp_ref: '90000545'
name: Citizens Bank Building
state: north-carolina
county: yancey
city: Burnsville
address: Town Sq.
gers_id: 1246e5a3-ff67-4e09-b809-09c499a17900
overture_version: 1
status: finished
held_reason: null
lon: -82.29992332500001
lat: 35.916776850000005
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000545
  substitute_text: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/90000545.pdf
sculpt: sculpt.py
anchor:
  lon: -82.29992332500001
  lat: 35.916776850000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000039c25895339354c092a68b5e57f5414017540a70309354c02d0f2d0d57f5414041a5a54d309354c049d4b0845af541402d735f73339354c0ae6b0fd65af5414039c25895339354c092a68b5e57f54140
  bbox:
  - -82.3000234
  - 35.9167191
  - -82.2998232
  - 35.9168346
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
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

# 90000545 — Citizens Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `stage-5.gltf` (= candidate; stage 4 is the judge gate).
Status held: independent judge scores 4/3/3/3.5/3 = 3.3 HELD (see JUDGE.md); stage-5 fix applied, awaiting re-judge.

## Evidence (NPS PDFs not digitized; substitute nomination text read, no photos)

Cache-shared/cache-ncE NPS Text/Photos PDFs are identical 22151-byte not-digitized
placeholders. Substitute nomination Section 7 text was read via NC HPO / NARA / web
extract (https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/90000545.pdf); no nomination photos were viewed, so colors/details beyond
text are inference, flagged below. Mapillary not used.

1925 three-story yellow-brick Renaissance Revival block, rectangular, faces Town Square north; two lower levels (single open banking space) with monumental fluted Corinthian pilasters, tall arches with brick voussoirs/granite console keystones/Corinthian imposts, two tiers tripartite windows in arches, granite balconnettes; granite entablature with sunbursts + paterae cornice; plain top story 1/1 sash single at end bays paired in middle bays, soldier course, corbelled granite cornice; primary facade middle three bays tall arches, end bays plain with brick rectangle/stone corner blocks, central entrance granite entablature/pediment; east side central arch flanked rectangular openings; rear/west plain. Front = north (+v), side = east (+u).

## Match decision

Chosen GERS `1246e5a3-ff67-4e09-b809-09c499a17900` v1, score 90.0, dist 0.0 m,
area 204.2 m², candidate name None, sources OpenStreetMap.
score 90.0 point-in-footprint, dist 0.0m, area 204.2m2, margin 58.5; identity strong. Note same footprint appears as rejected candidate for 79001767.
Anchor = footprint ring vertex-mean (-82.29992332500001, 35.916776850000005), never the NRHP point
([-82.29992512299998, 35.916777040000056]).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×12.8 m frame (u at -4°), roof massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7 text.
3. Refinement: cornice/bands, chimneys/porch/steps/cupola as documented; ornament simplified.
5. Judge fix (largest discrepancy only): tall middle-bay arches single panes instead of two tiers of tripartite windows; pilaster at u=0 blocking central arch/entrance; documented-plain rear/west walls fenestrated. Fix: built two tiers of tripartite panes in the three north arches (central lower tier flanks the entrance) and the east arch, balconnettes between tiers; moved pilasters between bays (u=-8.65,-5.4,-1.8,1.8,5.4,8.65) clear of arches/entrance; removed all rear/west openings (documented plain). Regression check vs stage-3: no other massing/openings changed except as stated; undocumented additions flagged by the judge removed where listed.

Eave/parapet 11.0m, low roof 11.7m inferred from documented three stories (tall banking levels + top story); Overture height 20.0 implausible, not used. Palette WALL=[0.78, 0.66, 0.42, 1] ROOF=[0.36, 0.36, 0.38, 1] ACCENT=[0.62, 0.6, 0.56, 1],
texture brick. Gaps/inference flagged in Evidence/Match above; unseen
elevations follow the documented rhythm.

## Judge reviews

# Judge review — 90000545 (independent judge J3)

Scores: 4/3/3/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: tall middle-bay arches are single panes instead of two tiers of tripartite windows, a pilaster sits at u=0 blocking the central arch/entrance, and documented-plain rear/west walls are fenestrated
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: three-story rectangular Renaissance Revival block, parapet/low roof and 11 m height are right and identity is strong (point-in-footprint). Openings: middle three tall arches, east central arch and top-story single-end/paired-middle pattern are the right programme, but arch infill, granite balconnettes at wrong height, and plain-wall windows contradict Section 7. Features: monumental pilasters, granite entablature/cornice bands and entrance pediment present simplified; sunbursts/paterae, voussoirs/keystones, soldier course absent. Materials: yellow-brick palette with granite accent is documented and reads pale in render; brick texture appropriate. Footprint: 18.0x12.8 m rectangle (230 m2) vs 204.2 m2 parallelogram footprint — corners overshoot.

## Regression / detail check

Regression/detail: top-story rhythm regular and evidence-based; centre pilaster overlapping door/arch is a placement regression to fix. Silhouette: no cupola/signage invented, cornice bands correct; ornament simplification acceptable once arch infill is built.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.

## Independent re-judge (RJ, stage-5 fix round)

Judge: NC independent re-judge RJ (did not sculpt/fix this model; no sculpt.py edits). Local only, no GitHub. Method: read README.md, JUDGE.md and sculpt.py; rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and rounds/stage-3.gltf with pipeline/render_gltf_png.py; regression-checked stage-5 against stage-3. Evidence text-only (substitute nomination Section 7; NPS PDFs not digitized, no photos). Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: Ornament is simplified away (sunbursts/paterae, voussoirs/keystones, soldier course, end-bay brick rectangles/stone corner blocks absent, east arch lacks its balconnette), and the 18.0x12.8 m rectangle overshoots the 204.2 m2 parallelogram footprint at the corners.
footprintProblem: none

Critique: Stage-3 largest discrepancy is fixed: three north tall arches and the east arch now carry two tiers of tripartite panes (central lower tier flanking the entrance) with granite balconnettes between tiers on the north front; pilasters moved between bays, clear of arches/entrance; documented-plain rear/west walls now have no openings (legible in render vs stage-3). Three-storey yellow-brick Renaissance Revival massing, parapet/low roof, granite entablature/cornice bands, entrance pediment and top-story single-end/paired-middle rhythm retained; point-in-footprint identity strong (score 90.0).
Regression vs stage-3: no regression — centre pilaster no longer blocks door/arch, plain-wall windows removed, top-story rhythm regular; no cupola/signage invented.
