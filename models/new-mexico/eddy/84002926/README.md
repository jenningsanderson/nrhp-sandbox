---
nrhp_ref: '84002926'
name: Hodges-Sipple House
state: new-mexico
county: eddy
city: Artesia
address: 804 W. Missouri Ave.
gers_id: ecab5335-ebef-408c-b502-f79006fc311b
overture_version: 4
status: finished
held_reason: null
lon: -104.4067525
lat: 32.838107775
eave_height_m: 3.7
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002926
sculpt: sculpt.py
anchor:
  lon: -104.4067525
  lat: 32.838107775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ba032b3d091a5ac00cbe7a26456b40401483763d071a5ac024004922456b4040c1841b3a071a5ac022084614496b40406605d039091a5ac09f854e19496b4040ba032b3d091a5ac00cbe7a26456b4040
  bbox:
  - -104.4068139
  - 32.8380473
  - -104.4066911
  - 32.8381683
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84002926 — Hodges-Sipple House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking north). Hodges-Sipple one-story artificial stone hipped-box cottage, porch turned colonnettes across facade separate roof, facade originally two centre doors flanked wide windows (one door filled), smooth lintels, corner quoins rock-face blocks painted white, asbestos hip roof pitch changes near eaves.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `ecab5335-ebef-408c-b502-f79006fc311b` v4, score 35.3, dist 4.7 m,
area 150.1 m², sources Microsoft ML Buildings.
Score 35.3 (>=34), 150m2 ML footprint SW of point at 804 W. Missouri even address north side front south (photo looking north, road evidence); NE candidate a6e9adaf rejected as across-street neighbour. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.4067525, 32.838107775), never the NRHP point
(-104.40664445999994, 32.83817133100007).

## Model / stages / palette / heights

1. Massing: square hipped-box cottage, separate porch roof.
2. Openings/features: centre door + filled door panel, wide flanking windows.
3. Refinement: turned colonnettes, porch rail, quoin corner bands, eave flare band.

Heights eave 3.7 m / total 6.0 m: One story + hip from Section 7/photo.
Gaps/inference: Filled door shown as panel; rear rhythm inferred.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): Original symmetrical two-centre-doors facade (one filled) not shown; corner quoins render as dark stripes

Stage-5 changes: original symmetrical facade restored on the core wall behind the porch: two centre doors, one shown filled as a stone panel with lintel, flanked by wide windows (door/windows were floating in the porch zone); quoins pale and subtle instead of dark stripes; flared eave band; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 84002926 Hodges-Sipple House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`84002926-render.png`, 4 azimuths; stage-2 render `84002926-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/4/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Original symmetrical two-centre-doors facade (one filled) not shown; corner quoins render as dark stripes
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story artificial-stone hipped cottage, separate porch roof on turned colonnettes and white paint match photo, but facade rhythm is generic one-door, filled door panel absent, and smooth lintels/quoins are wrong in render.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: asbestos hip pitch change near eaves and rock-face mould texture not readable. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: symmetrical facade restored behind porch with centre doors (one filled panel), flanking windows, subtle pale quoins and flared eave; no regression. Flanking windows are narrower than the photo's wide openings.
Re-judge scores: 3.5/3/3.5/4/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Flanking windows narrower than photo's wide openings
footprintProblem: none
