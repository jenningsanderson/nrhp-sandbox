---
nrhp_ref: '100008819'
name: Calhoun County High School
state: west-virginia
county: calhoun
city: Grantsville
address: 101-103 School St.
gers_id: afe327fd-8917-4062-b360-1bf56036dc6c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.093475445
lat: 38.91973135
eave_height_m: 10.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008819.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008819.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008819
anchor:
  lon: -81.093475445
  lat: 38.91973135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000099f4f752f84554c00bc6d2d1bb7543402d10f39bf84554c0b7932d37bd754340686a23e8f94554c058a59993bc754340b6357dd1f94554c09adcde24bc75434026eb26e7fa4554c0d6e0229cbb754340569dd502fb4554c0705d3123bc7543401f251bb4fc4554c0c4471f4ebb7543401af2199afc4554c0d0c7c6cdba754340a2009bbdfd4554c065cf543eba754340a217a4cffd4554c09be21698ba75434006369d53ff4554c00c42d4d8b97543409b8246fafe4554c0d15d6d20b875434089a18b3cff4554c0252eb6ffb7754340b368f0adfe4554c0f10cbf40b575434054ed8964fe4554c0f13ad164b575434037339f18fe4554c0cef45cf0b375434034492c29f74554c007019e59b77543408dd6ac8ef74554c01ec76a4eb9754340b1f44652f74554c00cb89d6cb975434075f002dbf74554c0be288b0cbc75434099f4f752f84554c00bc6d2d1bb754340
  bbox:
  - -81.0937089
  - 38.9195538
  - -81.0932105
  - 38.9198369
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008819 — Calhoun County High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` … `stage-5.gltf` (stage-4 = judged HELD candidate, stage-5 = candidate, pending re-judge).
Render in `render.png`.

## Evidence

1920-23 Collegiate Gothic Calhoun County High School (WV SHPO nomination substitute; NPS Text/Photos PDFs not digitized - placeholder): two-story rock-faced ashlar sandstone on English basement, five-part symmetrical 12-bay north facade, twin stone turrets accenting central half-round arched entrance, flat roof with stepped stone parapets and corner crenellations, 6/1 wood sash, nine-bay side elevations with projecting centre three bays and arched side entrances, original one-story rear wing (auditorium, six bays deep/eight wide) with light wells. 1953 gymnasium east is a separate contributing building, not in this footprint, not modelled.

## Match decision

Top candidate score 115, point-in-footprint, Overture name exactly 'Calhoun County High School', 819 m2. Identity verified. Footprint merges main block + rear wing + light-well area into a near-solid 41.4x21.5 m plan; rear wing modelled narrower than footprint south strip and light wells not carved - flagged merged.
Anchor = footprint ring vertex-mean (-81.093475445, 38.91973135),
never the NRHP point [-81.09354199999996, 38.91968000000003]. Footprint 818.9 m2,
dist 0.0 m, score 115.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Calhoun County High School'. Second candidate: 020538f7 score 24.7 area 94.5 name None.
Confidence: high identity, medium plan (merged light wells, SHPO substitute text, no photos). Footprint problem: merged main+rear wing+light wells.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.2 m, total 11.6 m. Eave 10.2 m / total 11.6 m (turret/parapet) from two stories + English basement in SHPO Section 7; Overture height 6.34 m / floors 4 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Fix round WV3a (stage-5, pending re-judge)

Applied JUDGE.md fix instructions (evidence re-checked in cache-wv3). Side elevations rebuilt to nine bays with projecting centre three-bay sections, arched side entrances with doors/transom/sidelights; front windows seated on actual end/centre projection vs recessed planes with stone lintels/sills and recessed paired entrance doors; rear wing separated from main block by modelled light wells (dark well floor, main rear-wall windows facing wells), wing eight bays wide / six bays deep; stepped parapets with corner/side crenellations; turret caps sized to turrets. Footprint remains merged main+wing+light wells in Overture (flag retained). Stage-5 = candidate.gltf (hash-verified); render.png regenerated. Verdict remains HELD pending independent re-judge; no self-judging.

## Judge reviews

# JUDGE — 100008819 Calhoun County High School

Independent judge (did not sculpt). Evidence: WV SHPO nomination substitute Section 7 in cache-wv3 (NPS Text/Photos not digitized; cache holds photo log/maps only, no exterior photos) — 1920-23 Collegiate Gothic, two-story rock-faced ashlar sandstone on English basement, five-part symmetrical 12-bay north facade, twin stone turrets with elongated 4/1 sash and flat roofs accenting the central half-round arched entrance, flat roof with stepped stone parapets and corner crenellations, 6/1 wood sash with stone sills/lintels, nine-bay side elevations with projecting centre three bays and arched side entrances, original one-story rear wing six bays deep/eight wide on a raised basement separated by light wells; render.png (rear/side) and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-storey flat-roof main block, projecting centre/end sections, twin turrets and one-storey rear wing present; parapet is a plain band rather than stepped with crenellations, turret caps are oversize square slabs, and the rear wing is attached solidly with no light-well gap. |
| Openings/bays | 3.0 | 12-bay front rhythm, central arch, basement and rear-wing eight bays modelled; side elevations have only four windows plus arch per floor instead of nine bays with projecting centre three bays, front windows float on the projection plane across recessed sections, and the main rear wall is blank. |
| Features | 3.0 | Turrets, crenellation blocks, water table, parapet band and entrance steps present as tokens; stepped parapets, deeply recessed paired doors/transoms, side-entrance sidelights and stone lintels/sills absent. |
| Materials/color | 3.5 | Sandstone ashlar family and dark flat roofs correct; rock-faced irregular coursing barely reads and trim/wall contrast is low. |
| Footprint fit | 3.0 | Score-115 point-in-footprint, exact name, 819 m2, extents traced; footprint merges main block, rear wing and light-well area, and the model neither carves the light wells nor separates the wing as documented. |

Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: The nine-bay side elevations with projecting centre three bays are reduced to four windows and an arch on flat side walls, and the rear wing/light-well arrangement is solid where the nomination describes a separated wing with light wells.

Specific fix instructions:
- Build the side elevations to nine bays with a projecting centre three-bay section and arched entrance with doors/sidelights/transom; seat front windows on their actual projection/recess planes.
- Separate the rear wing from the main block with light-well gaps (or explicitly model the wells), keep it six bays deep/eight wide on its raised basement, and add rear main-wall windows facing the wells.
- Replace plain parapet with stepped stone parapets and corner crenellations on front and side centre sections; size turret caps to the turrets and add stone sills/lintels.
- Regression/detail pass: front bay rhythm regular; silhouette turrets/flat parapet broadly correct, no spire/statue-type error. No prior judged round. Text-only judgement (no exterior photos in cache) — re-judge against photos when available.

footprintProblem: merged main+rear wing+light wells; light wells not carved and rear wing attached solidly

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv3 WV SHPO nomination Section 7 (NPS Text/Photos not digitized, text-only; 1953 gym separate/not modelled), sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf, hash-verified). Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (two-storey flat-roof main block on English basement, five-part projections, twin turrets and separated one-storey rear wing; projections shallow and dark roof slab dominates rear render); Openings/bays 3.5 (12-bay front seated on projection/recess planes, nine-bay sides with projecting centre three bays and arched entrances with sidelights, rear wing eight wide/six deep and rear-wall windows facing light wells; flanking wing entrances and 6/1 muntins absent); Features 3.5 (stepped parapets, corner/side crenellations, sized turret caps, water table, stone lintels/sills, recessed paired doors and steps present, turret/parapet detail token); Materials/color 3.5 (sandstone ashlar/dark flat roofs correct, rock-faced coursing and trim low-contrast); Footprint fit 3.0 (819 m2 exact-name extents traced and light wells now carved, but Overture polygon still merges main block, rear wing and light wells so internal plan remains approximate). Regression: front/side bay rhythms regular, turret/flat-parapet silhouette correct, no spire/statue error.

Final scores: 3.5/3.5/3.5/3.5/3.0 = 3.40
Verdict: HELD
Largest discrepancy: The merged main+rear-wing+light-well footprint still makes the carved light-well/rear-wing plan approximate inside a near-solid polygon, and front turret/stepped-parapet detail remains token in the rear-facing render, despite nine-bay sides and separated wing.
footprintProblem: merged main+rear wing+light wells
