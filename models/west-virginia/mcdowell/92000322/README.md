---
nrhp_ref: '92000322'
name: Peerless Coal Company Store
state: west-virginia
county: mcdowell
city: Vivian
address: S of US 52
gers_id: 67e1af0c-0ae9-4743-87c3-837c0387206c
overture_version: 2
status: finished
held_reason: null
lon: -81.49064702
lat: 37.417761410000004
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000322
anchor:
  lon: -81.49064702
  lat: 37.417761410000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000d8971183655f54c0aedc66857db54240d083166d695f54c044183f8d7bb542405981c6f1685f54c05d4cd82379b542409ba49eaa675f54c051fa42c879b54240d704076a675f54c0515c9f8378b5424000f7e1c5675f54c057337c5578b542401f865627675f54c09a00683975b54240b57faf32645f54c08ec23fb676b54240675595c7645f54c0fdcdd5a079b542406d5a84bd645f54c00f0bb5a679b54240d8971183655f54c0aedc66857db54240
  bbox:
  - -81.4908097
  - 37.4176399
  - -81.4904906
  - 37.4178931
publishable: true
footprint_problem: partial
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92000322 — Peerless Coal Company Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (stage-5 = candidate, held pending re-judge).
Render in `render.png`.
Stage 5 fix round (McDowell HELD, JUDGE.md fixes, cache-wv7 evidence re-checked): West wing rebuilt as its four documented bays: triple windows nearest the two-story centre, arched passage bay, then two single sash bays; wide transom over the centre door and display windows; east wing triple sash restored; east utilitarian side now has the service entrance and two secondary doors under an overhang with concrete platform and possible elevator projection; stone foundation distinguished, most exposed on the west rear wing. Name/date panel kept blank: inscription lettering not modelled. `rounds/stage-5.gltf` = `candidate.gltf`, pending independent re-judge; fixer did not judge.

## Evidence

1921 A.B. Mahood brick company store, irregular plan, stone foundation, two-story main block with one-story flanking wings, concrete parapet and fret, company name/date inscribed in concrete panel between triple multipaned second-floor windows and main entrance, center door with flanking display windows and wide transom, west wing four bays with triple windows and arched passage, west rear wing one/two stories, east service doors with overhang/platform. Section 7 + Photos viewed (stepped brick massing, parapet).


## Match decision

Top candidate score 35.3, dist 4.7 m, 440.3 m2; no exact-name candidate, size/plan converge with Mahood store. Accepted, flagged irregular/partial footprint.
Anchor = footprint ring vertex-mean (-81.49064702, 37.417761410000004),
never the NRHP point [-81.49050537699998, 37.41763816200006]. Footprint 440.3 m2,
dist 4.7 m, score 35.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Footprint problem: partial: irregular plan/wings approximated in footprint.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 / substitute evidence and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 9.4 m. Eave 8.6 m / total 9.4 m parapet from two-story store + photo; Overture height 5.74 m not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Review

Stage-5 fix applied per JUDGE.md; held pending independent re-judge. Fixer did not judge; JUDGE.md and county index unchanged by this round.

## Judge reviews

# JUDGE — 92000322 Peerless Coal Company Store

Independent judge (did not sculpt). Evidence: nomination Text Section 7 and Photos in cache-wv7 (1921 A.B. Mahood brick store, irregular plan, stone foundation, two-story main block with one-story flanking wings, concrete parapet and fret, inscribed name/date panel between triple multipaned second-floor windows and main entrance, center door with flanking display windows and wide transom, west wing four bays with triple windows and arched passage, one/two-story west rear wing, east service doors with overhang/platform and possible elevator shaft); README, render.png and sculpt.py inspected, geometry not edited. Triangular shards in the render are a painter's-algorithm artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Stepped two-story centre, one-story flanking wings, rear wing and flat parapet roofs match the documented massing; wings run full depth as plain rectangles. |
| Openings/bays | 3.0 | Triple upper windows, display windows and center door present, but west wing bays are single windows with no triple group or arched passage, and east service doors are modelled as windows. |
| Features | 3.0 | Parapet/fret bands, blank name panel and corner brackets present; inscription, transom, arched passage, east overhang/platform and elevator projection absent. |
| Materials/color | 3.5 | Red-brown brick with concrete trim is correct; stone foundation is only a trim band. |
| Footprint fit | 3.0 | Score 35.3 at 4.7 m, 440.3 m2, no exact-name candidate; size/plan converge but the irregular plan is approximated. |

Final scores: 3.5/3.0/3.0/3.5/3.0 = 3.20
Verdict: HELD
Largest discrepancy: The west wing loses its defining triple windows and arched passage, and the east utilitarian elevation loses its service doors, overhang and platform.
footprintProblem: partial

Specific fix instructions:
- Model west wing as triple windows nearest the centre, arched passage bay, then two single sash bays; add wide transom over center door/display windows.
- Put service doors, overhang, concrete platform and elevator projection on the east side; distinguish the stone foundation, especially on the west.
- Keep the name/date panel and fret, with lettering recorded as not modelled if it stays blank.
- Regression/detail pass: facade rhythm regular, flat-parapet silhouette correct, no spire/statue-type error; no prior judged round.

## Independent re-judge (stage 5)

Independent re-judge (did not sculpt/fix). Stage-5 candidate/render/README/sculpt.py inspected against prior JUDGE.md evidence and fix instructions; geometry not edited. Triangular shards are a painter's-algorithm render artifact, not scored as geometry. Bar: mean>=3.5, none<3, footprint>=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Stepped two-storey centre, one-storey flanking/rear wings and flat parapet roofs match documented massing. |
| Openings/bays | 4.0 | West four bays now triple windows, arched passage, two sash; centre transom/display and east service doors present. |
| Features | 3.5 | Parapet/fret, blank name panel, east overhang/platform/elevator projection present; lettering not modelled. |
| Materials/color | 3.5 | Red-brown brick, concrete trim and distinguished stone foundation correct. |
| Footprint fit | 3.0 | 440.3 m2 at 4.7 m; irregular plan approximated, no exact-name candidate. |

Final scores: 3.5/4.0/3.5/3.5/3.0 = 3.50
Verdict: PASS
Largest discrepancy: Irregular plan remains rectangularised and inscription lettering is absent.
footprintProblem: partial

Specific fix instructions:
- No required fix for pass; optional refinement of largest discrepancy above.
- Regression/detail pass: documented rhythm/silhouette checked against prior round; no new spire/statue-type error introduced.
