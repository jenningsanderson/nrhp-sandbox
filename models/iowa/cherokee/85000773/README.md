---
nrhp_ref: '85000773'
name: Cherokee Public Library
state: iowa
county: Cherokee
city: Cherokee
address: 215 S. 2nd St.
gers_id: 58530b0f-0fb8-4da7-8a7e-0cb660a62468
status: held
held_reason: independent re-judge stage-5 mean 3.20 below pass bar / footprint fit 2.5 below gate; see JUDGE.md Re-Judge
lon: -95.5520793125
lat: 42.748594375
eave_height_m: 5.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000773.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000773.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000773
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: independent re-judge stage-5 mean 3.20 below pass bar / footprint fit 2.5 below gate; see JUDGE.md Re-Judge
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-6 stage-5; see JUDGE.md Re-Judge"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.5520793125
  lat: 42.748594375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000011000000a110018750e357c049a0c1a6ce5f4540e59b6d6e4ce357c067b96c74ce5f45408c6a11514ce357c0946de00ed45f4540c51a2e724fe357c0d55c6e30d45f4540dd5cfc6d4fe357c063b5f97fd55f4540fb5b02f04fe357c033315d88d55f45402ae09ee74fe357c092054ce0d65f45401c9947fe60e357c07aa9d898d75f4540a54e401361e357c0b8770dfad25f454048e2e5e95ce357c0a60c1cd0d25f4540e8d9acfa5ce357c0a2b77878cf5f45408a05bea25be357c001c0b167cf5f454072c3efa65be357c0e4da5031ce5f454052f17f4754e357c09180d1e5cd5f454082751c3f54e357c0c58d5bcccf5f4540b952cf8250e357c0b4226aa2cf5f4540a110018750e357c049a0c1a6ce5f4540
publishable: false
---

# 85000773 - Cherokee Public Library

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
evidence. No generic generator, no photo textures, regular strip-built
windows (no bowtie/X), wall material carries baseColorFactor. Index/county
README are the coordinator's; not touched here. Status: **HELD — independent judge W2-6, mean 3.10**. Text+Photos digitized and read/viewed; Mapillary not needed. NPS cache-first in iowa-2026-12-31/nps-cache,
sequential paced fetch, no 429.

## Evidence (nomination Section 7 read; photos viewed where digitized)

1905 Carnegie library, parapetted box plan with distyle portico, central pavilion and recessed wings, generous tall arched windows (2 per wing on east facade, 3 on south side), raised basement, brick with stone trim, elevator addition noted in 1985 photos; 1997-98 two-floor west addition is outside the historic block modelled.

## Match decision / footprintProblem

Index GERS 58530b0f kept but footprintProblem too-big: 103.6x32.7 m merged polygon joins the historic east block (x 23.7..44.7, y -11.8..7.6 local) to a long west addition/neighbour; only the east historic lobe is modelled, offset east of the vertex-mean anchor so placement is true. Exact library location 42.74878,-95.551828 sits at the lobe NW corner. footprint_problem: too-big (single INDEX_SCHEMA vocabulary value).

## Stages

1. Massing: footprint-locked volumes, roof forms, porches/bays/cupola as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination counts, regular rectangles/arches.
3. Materials/refinement: bands/cornices/brackets, coursing/clapboard lines, signs, foundation. Candidate = stage 3, held pending independent judge.

## Palette / heights

One tall story over raised basement, parapetted flat roof to 6.4 m, distyle portico east. Wall [0.52, 0.3, 0.22, 1], roof [0.34, 0.32, 0.3, 1], accent [0.18, 0.24, 0.3, 1] (brick texture). Eave 5.6 m, total 6.4 m (nomination dimensions where given, else photo proportion).

## Gaps

- East historic lobe only; west addition/merged neighbour not modelled; pavilion/wing split estimated.

## Independent judge (W2-6)

Independent judge (did not sculpt), 2026-12-31, stage 3: massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5, mean 3.10 — **HELD**, status `held`, footprint_problem `too-big`. Full critique/fixes in `JUDGE.md` (package-only, not committed). Evidence: nomination Text+Photos from nps-cache (Section 7 read, photos viewed).

## Independent re-judge (stage 5, 2026-12-31)

Verdict **HELD**, mean 3.20 (massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5); footprint_problem: too-big; status: held; publishable: false. Prior mean 3.10. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Stage-5 parapet trim line over dark inset roof and layered portico entablature (architrave/frieze/cornice, dentils) verified in candidate (=stage-5 hash) re-rendered to /tmp by re-judge — package render.png is still stage-3, coordinator to re-render. Largest discrepancy: footprint gate — 103.6x32.7 m merged GERS polygon joins historic east lobe to long west addition/neighbour, only estimated east lobe modelled offset from vertex-mean anchor, so fp 2.5 fails regardless of facade; secondarily dark flat roof plane still dominates and swallows pavilion/wing parapet relief vs photo, and two arched pavilion windows flanking the door are not in the 1985 east photo (pavilion blank but for arched entry). Fixes: coordinator split/rematch footprint or keep too-big gate explicit; remove pavilion flank windows, give entry its arched transom, raise parapet/cornice relief above roof plane, re-render render.png from stage-5. Regression/detail: improved features (+0.5, entablature/cap); arched wing windows (2/wing east, 3 south) regular, no bowtie/X, distyle portico/steps/LIBRARY frieze retained, no spire/statue confusion. Evidence: nomination Text+Photos from iowa-2026-12-31/nps-cache, prior JUDGE.md, stage-5 render/candidate (candidate hash = rounds/stage-5.gltf), sculpt.py for unseen elevations. Full review in `JUDGE.md` (Re-Judge section). This supersedes the stage-3 judge scores and held-pending-re-judge note above. No sculpt edits made by re-judge. Index/county README sync is coordinator's.
