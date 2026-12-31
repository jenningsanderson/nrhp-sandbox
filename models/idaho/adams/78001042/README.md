---
nrhp_ref: '78001042'
name: Pacific and Idaho Northern Railroad Depot
state: idaho
county: adams
city: New Meadows
address: U.S. 95
gers_id: 65f86eb8-8aa7-4339-8192-630acc9b59df
overture_version: 2
status: held
lon: -116.287908775
lat: 44.9704957
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001042
sculpt: sculpt.py
anchor:
  lon: -116.287908775
  lat: 44.9704957
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000761bd47e6b125dc08662e1da3f7c4640d345afab6e125dc056de44e33f7c4640cd40c0b56e125dc025cff57d387c46409e1be43f6e125dc0fb4f487c387c46407ab82e466e125dc0099ae0e5337c46405e633cef6b125dc0f75c01e0337c464081c6f1e86b125dc084054191387c46407016e5886b125dc0ef456a90387c4640761bd47e6b125dc08662e1da3f7c4640
  bbox:
  - -116.2880072
  - 44.9703331
  - -116.287811
  - 44.9706997
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001042 — Pacific and Idaho Northern Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-4.gltf` (= candidate, re-root fix). Stage-5: `rounds/stage-5.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Italianate depot, bracketed hipped roof, round-arched south entry, one-story freight office west, roofed platform north by tracks, bracketed roofs, centered triangular dormer. Photo rear from southeast three arches. Main+freight wing modelled.

## Match decision

Chosen top candidate 65f86eb8 (554.2 m2, 12.5 m): long N-S depot outline (15.5x40.6 m) west of S Commercial Ave, matching main two-story block + west freight office + north platform; build re-split along the long axis (main south, freight north-west, platform north), south arched entry kept. Rejected 678fa900 (42.0 m2, 25.2 m) and 5617e25a (240.1 m2 round outline, 30.9 m). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `65f86eb8-8aa7-4339-8192-630acc9b59df` v2, score 27.5, dist 12.5 m, area 554.2 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.287908775, 44.970495700), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5x40.6 m block on footprint axes (u at 180°, front at +v, centre offset OU=0.0 OV=-2.3 in envelope), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, crosses as documented; lettering not modelled.

Heights eave 6.6 m / total 9.0 m from nomination form and
photo proportion. Palette wall [0.55, 0.28, 0.2, 1], roof [0.45, 0.44, 0.43, 1], accent [0.85, 0.82, 0.76, 1],
texture brick. Gaps: unseen elevations follow documented rhythm; front
orientation inferred from photo caption/address, flagged where assumptive.
Mapillary not used — NPS text/photos sufficient.

## Stage-5 fix (2026-12-30, post-re-root)

Stage-5 fix: bracketed eaves on front, both main sides, freight wing and platform; centred triangular dormers enlarged with window planes seated at the eave line front and back; regular upper sash and round arches, side openings split between main block and freight wing so none float over the freight roof. Status remains held pending independent re-judge; pre-re-root JUDGE.md scores not updated here.

## Stage 6 fix (2026-12-30)

Stage 6 fix: Main block and freight wing at evidence scale in merged envelope (freight shortened, rest empty); taller/steeper hip; three tall arches enlarged; triangular dormers enlarged; dark glazing. Merged cap stands. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-6.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Judge — 78001042 Pacific and Idaho Northern Railroad Depot (adams, Idaho)

Independent critical judge (did not sculpt this model). Compared candidate.gltf renders (both isometric sides) against nomination Section 7 text and Photos PDF in cache-tranche1-1, plus idaho-matches.json match evidence. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Wall texture is embedded in the glTF; the flat renderer's tan default was not scored as wall color.

Scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: Bracketed eaves and centered triangular dormer are missing/weak and upper windows are tiny star-mullioned slots; match is assumptive
footprintProblem: unsure-match

Photo: two-story brick Italianate depot, bracketed hipped roof, three round arches, one-story freight wing, roofed platform. Model recognizably captures hip roof, three arches, freight wing and platform; L-shaped 171 m2 footprint 16.3 m from point is plausible but unproven. Fix: eave brackets, dormer, regular sash; verify footprint identity.

## Independent re-judge — stage-5 (2026-12-30, post-re-root)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-5.gltf at four rotations vs nomination Section 7 + Photos PDF (cache-tranche1-1), checked regression/orientation against prior pre-re-root JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Pass: mean>=3.5, none<3, footprint>=3.
Final scores: 3/2/3/3/3 = 2.8
Verdict: HELD
Largest discrepancy: Three tall round arches are miniaturised under a shallow hip-roof slab; triangular dormer tiny, freight wing over-long and low
footprintProblem: merged (15.5x40.6 m depot outline incl. freight/platform)

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Tall arches and triangular dormers enlarged, but freight wing remains over-long/low and upper windows tiny under hip slab in merged depot outline
footprintProblem: merged
