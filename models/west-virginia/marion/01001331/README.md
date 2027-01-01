---
nrhp_ref: '01001331'
name: Wilson School
state: west-virginia
county: marion
city: Mannington
address: 917 E. Main St.
gers_id: 546a8f1a-3f34-4a2d-9efe-78d4633ae8b0
overture_version: 1
status: finished
held_reason: null
lon: -80.3345322
lat: 39.52562126666666
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001331
anchor:
  lon: -80.3345322
  lat: 39.52562126666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bf380202671554c03aa6385849c34340469737876b1554c08d76813749c34340d53a16806b1554c053acbfca46c34340291197d2691554c077267ed646c34340ff91e9d0691554c0faf02c4146c343402a73f38d681554c05f2c674a46c343401e520c90681554c0a6d82cf246c343404edce0fa661554c0ca52ebfd46c34340bf380202671554c03aa6385849c34340
  bbox:
  - -80.334688
  - 39.5255815
  - -80.3344104
  - 39.5256758
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001331 — Wilson School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: Wilson School Collegiate Gothic, symmetrical two-story rectangular raised basement, red brick common bond, 4ft watertable sandstone band, center section projects 2ft, sandstone four-centered arch recessed double entry, ribbon window 5x 6/6 above, crenellated parapet sandstone cap ball finials corners, rear porch. Other-name museum candidate. Footprint 204m2 with rear notch; model flat parapet block.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/01001331-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 204.9m2, name West Augusta Historical Society Museum, evidence ['point-in-footprint', 'dist 0.0m']; flag: other-name museum match.
Anchor = footprint ring vertex-mean (-80.3345322, 39.52562126666666), never the NRHP point [-80.33460739999998, 39.52561362100005].
Footprint 204.9 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap'], name West Augusta Historical Society Museum.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (brick), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m. 2 stories raised basement + crenellated parapet.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Projecting center section with raised crenellated parapet, sandstone cap, merlons on front/sides/center and ball finials at corners; true ribbon windows (five 6/6 per flanking section both floors, 3+3 center above entry); four-centered arch surround with recessed double entry, taller sandstone watertable, basement windows and rear porch.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Ribbon windows made legible as individual 6/6 sash: trim piers between lights, meeting rails, lintels and sills on both flanking ribbons and the center ribbon; sandstone four-centered arch surround rebuilt with piers, stepped arch head and keystone; side windows given sash crosses; pale long-strip flat roof cap under the crenellated parapet.

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 01001331 Wilson School

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.00)

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 3.5 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Two-story red-brick flat-roof block, sandstone watertable/coping and arched entry match broadly and footprint is point-in at 204.9 m2. Against Section 7/photo, the projecting center section and higher center parapet are absent, crenellation and ball finials are not modelled, and the defining five-wide 6/6 ribbon windows in each flanking section (and 3+3 center ribbon above entry) are replaced by sparse tall individual windows.

**Largest fix:** Model projecting center/raised crenellated parapet with finials and true ribbon-window groupings on both floors.

Final scores: 3.0/2.5/2.5/3.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)

Projecting center section, raised crenellated parapet with merlons/ball finials, red brick and sandstone watertable/cap now read clearly against the photo and the 204.9 m2 point-in footprint fits; window scale/legibility keeps it just below the pass bar. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: flanking ribbon windows render as oversized dark panels rather than five legible 6/6 sash per section, and the four-centered arch entry surround is weak.
footprintProblem: none

## Re-judge — stage 6 (independent, did not sculpt/fix)

Projecting center, raised crenellated parapet with ball finials, sandstone watertable/cap, four-centered arch entry and segmented five-wide ribbon windows (3+3 center) now match photo/Section 7 on the 204.9 m2 point-in footprint; side windows remain oversized dark panels. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: side-elevation windows are oversized dark panels versus the documented sash rhythm.
footprintProblem: none
