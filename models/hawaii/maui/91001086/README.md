---
nrhp_ref: 91001086
name: Hana District Police Station and Courthouse
state: hawaii
county: Maui
city: Hana
address: Uakea Rd.
gers_id: 6f638555-327e-4c13-8060-e99fdb592458
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged footprint (129m2 vs 39m2 courthouse); placement inferred
lon: -155.98667427272727
lat: 20.758972845454544
eave_height_m: 3.1
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001086.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001086.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001086
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged footprint (129m2 vs 39m2 courthouse); placement inferred
  sculptor_agent: 783528c8-6ebe-464b-bf66-e7ce6518f276
  judge_agent: 3a374ba9-49ce-4db6-b5e6-71eb0d10c9de
  fix_agent: 0a4ddeb0-503a-459f-9671-2a52f0e91ab6
  rejudge_agent: 45c6a495-bbef-43a2-8c81-81f60486bd10
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.98667427272727
  lat: 20.758972845454544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000b0000004ae4ccc0927f63c04746bd9646c23440186cd910927f63c0032be2cf4bc2344008f53e9f927f63c0e91e23ea4fc23440796869b8927f63c05a7ee02a4fc2344014724ae5927f63c095d8107750c23440bbb31b22937f63c0d23eb1a94ec234405958cbf8927f63c032d758784dc23440cffef62b937f63c06e991df34bc23440b8770dfa927f63c0c8d0b1834ac234405b94d920937f63c0f8e4bc5a49c234404ae4ccc0927f63c04746bd9646c23440
  bbox:
  - -155.9867153
  - 20.7588896
  - -155.9865803
  - 20.7590403
publishable: false
---

# 91001086 - Hana District Police Station and Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **PENDING-JUDGE**.

## Evidence (nomination Section 7 read; photos viewed)

- Section 7 + continuation: one-story single-wall frame courthouse (1871), 16 x 26 ft rectangular plan, front-facing corrugated-metal gable roof, pent-roofed front porch, tongue-and-groove walls, shingled front gable, on posts over stone/concrete, porch with three concrete steps and simple lumber balustrade, four windows each side (originally double-hung, now jalousie), centered door; separate board-and-batten lock-up (1889) to rear, gable metal roof, three cells, no windows, plank doors, two small barred vents below roofline; outhouse also on property.
- Photo (1988, front/side looking north): white frame building, shingled front gable, pent porch with posts/rail, side windows with wide trim.

## Match decision

Nearest candidate `6f638555` (14.7 m, 128.7 m2 irregular) accepted with flag: far larger than the 39 m2 courthouse, so it likely merges courthouse + lock-up/addition. Alternatives `80a884bf` (21.8 m, 100 m2 rotated square) and `2512fef9` (36.6 m, 214 m2) are farther and no better in size. Both documented buildings modelled within/near the footprint (courthouse SW, lock-up behind NE); outhouse omitted. Anchor unverified.

## Stages

1. Massing: 7.9 x 4.9 m courthouse on posts under metal gable, pent porch with deck/posts, lock-up behind under its own gable.
2. Openings/features: centered door, four windows per side, porch balustrade + three steps, three lock-up plank doors with barred vents.
3. Materials/refinement: clapboard texture, shingled front-gable panel, exterior girt, porch sign board, lock-up plinth. Candidate = stage 3, PENDING-JUDGE.

## Palette / heights

White painted frame, grey corrugated metal roofs, dark shingled gable, dark glazing. Courthouse eave 3.1 m, ridge 5.2 m; lock-up ridge 4.4 m.

## Gaps

- Footprint merge means exact courthouse/lock-up placement is inferred; model extends past footprint at lock-up end.
- Outhouse and interior courtroom not modelled; jalousie slats approximated as sash.

## Stage 5 fix round (judge HELD 3.00)

Porch/front-gable legibility: dark shingled front gable now a full
proud triangle with white border (was a small floating panel), porch
posts thickened, fascia + smaller sign board, front balustrade split with
a gap at the steps, girt moved below window sills (was crossing windows).
Lock-up differentiated: cream board-and-batten cladding with dark battens
on the door face, ridge lowered 4.4->4.15 m so it reads ancillary.
White frame / light corrugated roof colours now render; panelized planes
(four side windows and three lock-up doors all read). Candidate = stage 5
(`rounds/stage-5.gltf`), render re-viewed. Held flag unchanged (merged
footprint, placement inferred, anchor unverified); no GERS/match change.

## Judge reviews

# Judge review — 91001086 Hana District Police Station and Courthouse

Final scores: 3.5/3.0/3.0/3.0/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Footprint/placement inferred from 129 m2 merged polygon; porch/front-gable identity and lock-up doors read poorly in render.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (/5, 0.5 steps). Pass bar: mean>=3.5, none<3, footprint>=3.

Independent judge (did not sculpt). Read README/sculpt.py, viewed render.png, Section 7+continuation and photo.
- Massing/roof 3.5: 16x26 ft courthouse, front gable, pent porch and separate rear lock-up modelled; roofs oversized/grey and lock-up sits as a near-equal second house rather than clearly rear ancillary.
- Openings/bays 3.0: code has centred door, four windows/side, three lock-up plank doors + barred vents; render shows three courthouse windows and only two lock-up doors clearly, jalousie/sash detail absent.
- Features 3.0: posts, steps, balustrade, shingled gable panel, girt/sign present in code but porch is compressed/messy in render and shingled front gable (photo's identity feature) does not read.
- Materials/color 3.0: white frame becomes tan, corrugated metal is flat grey with no corrugation; board-and-batten lock-up indistinguishable from courthouse.
- Footprint fit 2.5: nearest 128.7 m2 irregular footprint vs 39 m2 courthouse; courthouse+lock-up placement inferred and model extends past footprint at lock-up end, anchor unverified. Match plausible, not verified.
Regression/detail: window rhythm regular in code; detail pass fails porch/gable legibility. Fix viewpoint-verifiable porch, differentiate lock-up cladding, verify placement.

## Re-judge (independent, stage-5 fix)

Re-judge scores: 3.5/3.5/3.0/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Placement inferred from 129 m2 merged courthouse+lock-up footprint (model extends past it at lock-up end, anchor unverified); porch/shingled front gable still compressed and barely read from render viewpoint.

Independent re-judge (did not sculpt). Read JUDGE.md/README/sculpt.py, viewed render.png, nomination cache text/photos. Massing 3.5: 16x26 ft courthouse on posts, front metal gable, pent porch and lower rear lock-up (ridge 4.15 m) read ancillary. Openings 3.5: four side windows and three lock-up plank doors with vents now all legible; centred door behind porch. Features 3.0: thickened porch posts, split balustrade/steps, fascia/sign and proud dark shingled gable in code, but porch remains messy in render and gable identity weak. Materials 3.5: white frame and light corrugated roofs render; cream board-and-batten lock-up differentiated, corrugation/jalousie detail absent. Footprint 2.5: unchanged merged/inferred placement.
Regression check: no regression; window/door legibility and lock-up differentiation improved, regular four-window rhythm preserved, girt no longer crosses windows. HELD on footprint (<3) and mean (<3.5).
