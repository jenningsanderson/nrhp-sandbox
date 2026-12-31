---
nrhp_ref: 80000288
name: Woodsville Opera Building
state: new-hampshire
county: grafton
city: Woodsville
address: 67 Central St.
gers_id: aa5bcec9-a088-4e0a-876b-58674afaccda
overture_version: 2
status: finished
held_reason: null
lon: -72.03762
lat: 44.1523412
eave_height_m: 11.0
total_height_m: 19.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000288
sculpt: sculpt.py
anchor:
  lon: -72.03762
  lat: 44.1523412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000022ef66576b0252c0e46b2ae67b1346407345ce67650252c0af44fbb37a1346403875d487640252c0220f8ea383134640a1eb0c9d680252c074a554788613464000f1a952690252c000039c397f134640f9fc8bfb6a0252c04e582c8f7f13464022ef66576b0252c0e46b2ae67b134640
  bbox:
  - -72.0378016
  - 44.1521821
  - -72.0373859
  - 44.1525412
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a0597ff2-7592-4821-b8d2-41769d661726
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000288 — Woodsville Opera Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1890 3-story red water-struck brick English-bond Romanesque Revival/Panel Brick opera block, trapezoidal, 4 bays E 3 bays N, 2-story NE-corner oriel brackets/pilasters paired 1/1 sash, clock tower ogival cap+belfry sheet-metal gray/black, panelled brick parapet stepped N granite 1890 date block, 3rd-story single/triple/paired 1/1 transoms granite lintels, 2nd Romanesque arch transoms, principal N entrance large 2-story Romanesque arch terra-cotta pateras granite imposts 'Opera Block' sign, storefronts plate glass tinted transoms, 1-story bank addition N/W red brick stepped parapet sheet-metal cornice 3 plate windows. Photos PDF not digitized - text only.

## Match decision

Chosen top candidate exact name point-in-footprint score 115, 819m2 outline = main block + NW 1-story addition notch.
Chosen GERS `aa5bcec9-a088-4e0a-876b-58674afaccda` v2, score 115.0, dist 0.0 m,
area 819.4 m², name Woodsville Opera Building, sources OpenStreetMap, Microsoft ML Buildings.
Identity: confident (point-in-footprint, name exact, score 115); photos not digitized.
Anchor = footprint ring vertex-mean (-72.0376200, 44.1523412), never the NRHP point
(-72.03775858399996, 44.15228581200006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -8°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.
5. Fix round (stage 5): stepped half-block upper massing removed — full trapezoidal 3-story block with panelled brick parapet, granite coping, regular panel divisions and 1890 date block; east elevation corrected to 4 bays, north to 3 bays with centre 2-story Romanesque entrance; clock tower/oriel changed from trim-white to brick with sheet-metal belfry and stacked-cone ogival cap (cone+pyramid finial removed). Regression check: storefront/arch/transom rows regular per bay.

Heights eave 11.0 m / total 19.1 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient except photos not digitized; detailed Section 7 used.

## Judge reviews

# Judge review — 80000288 Woodsville Opera Building
Judge agent: 735c9d8b-84b2-4528-a116-cc7bc438ff6b
Final scores: 2/3/3/3/4 = 3.0
Verdict: HELD
Largest discrepancy: Upper massing is a stepped half-block; rebuild as full trapezoidal 3-story block with panelled parapet.
footprintProblem: none
Brick opera block, NE oriel, clock tower and one-story bank addition are attempted.
East bays are five rather than four; Romanesque arches/storefronts are regularized and sign is a plain panel.
Clock tower is trim-white rather than brick/sheet-metal and ogival cap becomes cone plus pyramid finial.
Exact-name point-in-footprint identity is confident; failure is model massing, not footprint.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/4 = 3.8
Verdict: PASS
Largest discrepancy: Plan is rectangular, not trapezoidal; 'Opera Block' sign and oriel bracket/pilaster detail still plain (text-only evidence).
footprintProblem: none
Strong improvement on prior 3.0: full 3-story block with panelled parapet/date block, east 4 bays/north 3 bays corrected, brick tower with sheet-metal belfry and stacked-cone ogival cap.
Arch/storefront/transom rows regular per bay, no complexity-without-evidence regression.
