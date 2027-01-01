---
nrhp_ref: '100012517'
name: Hutchinson-Parsons-Fulk Mail Pouch Barn
state: west-virginia
county: jackson
city: Sandyville
address: 8881 Parkersburg Road
gers_id: 6d749933-97f5-4a35-8988-71fb7235df77
overture_version: 4
status: finished
held_reason: null
lon: -81.6458889
lat: 38.92899075
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012517
anchor:
  lon: -81.6458889
  lat: 38.92899075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000977accf6576954c02488a9e3e7764340f2b4fcc0556954c0c052a74de676434022b2fe85546954c03501d072ea764340c877cebb566954c09936d208ec764340977accf6576954c02488a9e3e7764340
  bbox:
  - -81.6459939
  - 38.9289033
  - -81.6457839
  - 38.9290782
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012517 — Hutchinson-Parsons-Fulk Mail Pouch Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Mail Pouch barn c.1940, wood-frame gambrel roof, vertical planks, corrugated metal roof, cut-stone foundation, small vented cupola, enclosed east lean-to with standing-seam roof, sliding west doors, red west/lean-to/cupola, identical black Mail Pouch signs with blue borders and yellow/white lettering on north and south sides (lettering not modelled, sign panels modelled). Substitute SHPO nomination form (NPS PDFs not digitized); photo: red gambrel end, centre sliding door with white Z braces, cupola.
Substitute source: WV SHPO nomination form https://wvculture.org/wp-content/uploads/2026/01/WV_JacksonCo_HutchinsonParsonsFulkMailPouchBarn_form.pdf (NPS Text/Photos not digitized).

## Match decision

Point-in-footprint score 90, 198.2 m2 rectangle incl. lean-to; accepted. NPS Text/Photos placeholder, SHPO substitute used and labelled.
Anchor = footprint ring vertex-mean (-81.6458889, 38.92899075),
never the NRHP point [-81.64584903099995, 38.92898107800005]. Footprint 198.2 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (board-and-batten), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.4 m from nomination
description + photo proportion; Overture height 4.28826379776001 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Stage 5

Stage 5 fix (judge 3.40 HELD, pending re-judge): Mail Pouch sign panels shrunk to documented proportion with border and three abstract lettering bands on both long sides (pale trim on black field; shared palette has no blue/yellow, lettering not modelled), white Z-brace framing on west sliding doors, cupola vent slats, gambrel rebuilt as explicit planes (eave/break/ridge) meeting without offset notch. Rebuilt, rounds/stage-5.gltf == candidate.gltf, render.png regenerated and viewed.
Status remains HELD pending independent re-judge; fixer did not judge.

## Judge reviews

# JUDGE — 100012517 Hutchinson-Parsons-Fulk Mail Pouch Barn

Independent judge (did not sculpt). Evidence: WV SHPO substitute form/photo in cache-wv6 (NPS PDFs placeholder), README evidence/match, render-100012517.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Gambrel massing approximated by stacked gables with east lean-to and cupola; gambrel break/ridge offset reads awkwardly in render. |
| Openings/bays | 3.0 | Centre sliding west door and lean-to door present; white Z-braces absent and sign panels dominate both long sides as blank black rectangles. |
| Features | 3.0 | Cupola and sign panels present; Mail Pouch signs lack blue border and yellow/white lettering bands, vented cupola detail token. |
| Materials/color | 3.5 | Red barn walls, black sign field and dark corrugated roof correct; lean-to/cupola red, stone foundation pale. |
| Footprint fit | 4.0 | Point-in-footprint score 90, 198.2 m2 rectangle incl. lean-to; plan fits well. |

Final scores: 3.5/3.0/3.0/3.5/4.0 = 3.40
Verdict: HELD
Largest discrepancy: The identity Mail Pouch signs are blank black slabs without blue border or lettering bands, and the sliding door lacks its white Z-braces.
Specific fix instructions:
- Add blue sign border and yellow/white horizontal lettering bands (abstract bars, no text needed) inset on both sign panels; shrink panel height to documented proportion.
- Add white Z-brace framing to west sliding doors and vent slats to cupola.
- Smooth gambrel profile so lower/upper slopes meet without ridge offset notch.
- Regression/detail: no window rhythm to regress (correctly blank); signage is the silhouette/identity defect, cupola correct, no chimneys/dormers.

footprintProblem: none

## Re-judge — stage 5 (independent, did not sculpt/fix)
Verified candidate==rounds/stage-5.gltf and viewed render.png against SHPO sheet. Fixes land: sign panels shrunk with border and three abstract lettering bands on the long side, white Z-brace framing visible on west sliding doors, cupola venting present, and gambrel planes meet without the prior ridge-offset notch. Regression/detail: correctly windowless with no invented chimneys/dormers, but lettering bands triangulate into glitchy triangles and palette lacks the documented blue border/yellow lettering, so signs read abstract rather than Mail Pouch lettering. Footprint fit remains good (198.2 m2 rectangle incl. lean-to).
Final scores: 3.5/3.5/3.5/3.0/4.0 = 3.50
Verdict: PASS
Largest discrepancy: Sign lettering bands are glitchy abstract triangles without the documented blue/yellow Mail Pouch colours.
footprintProblem: none
