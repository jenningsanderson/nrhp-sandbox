---
nrhp_ref: '100003344'
name: Carver Central High School
state: mississippi
county: covington
city: Collins
address: 104 Carver Dr.
gers_id: 57b7f573-d181-4439-be9c-9fa6b8787fe6
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.56481261818182
lat: 31.647313863636363
eave_height_m: 4.2
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003344
sculpt: sculpt.py
anchor:
  lon: -89.56481261818182
  lat: 31.647313863636363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000e8cfc831236456c0c330bb82c8a53f4094b42ca9246456c05155fc3acba53f4027de5c57276456c041b1ba7abaa53f40b57867a3296456c09c5bd71eaca53f40b6f1cc70286456c06ef717e6a9a53f40d4dc651a286456c0ae6aa400aca53f40b00683c6276456c08b389d64aba53f40750b13fc256456c02de0af13a8a53f40d04543c6236456c050fb52e4b5a53f4076b52627246456c0ba21d797b6a53f40ddcb22b9216456c0e20d1fc7c5a53f40e8cfc831236456c0c330bb82c8a53f40
  bbox:
  - -89.5650414
  - 31.6470959
  - -89.5645583
  - 31.6476323
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003344 — Carver Central High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 7-building Equalization-era campus (1954-c.1965); modelled building is Main Hall / former high school (1957), just north of J.R. Todd elementary at a slight angle (Section 7 layout).
- Main Hall: 1-story concrete block with red scored-brick veneer, flat roof except projecting library section at south end with reverse-shed raised roof, paired groups of 3 windows, continuous concrete sill east/west, entrances at north/south ends and center west.
- Other campus buildings flagged, not modelled: Todd elementary, gym/cafeteria, vocational, 5th/6th grade hall, music hall, teacher house. Photos in nomination Text PDF viewed.

## Match decision

- GERS `57b7f573-d181-4439-be9c-9fa6b8787fe6` (Overture 2026-12-16.0, version 5,
  sources ['OpenStreetMap', 'Microsoft ML Buildings'], score 30.0, dist 71.0 m,
  area 1180.9 m2, ML height 3.84588623046875).
- campus polygon overlap (score 30, no point score); identity by Section 7 layout: northernmost long building at slight angle to Todd elementary (70a04f91). Footprint 1180.9 m2 appears merged with the perpendicular hall behind; annex wing flagged.
- Anchor (-89.56481262, 31.64731386) = footprint ring vertex-mean;
  NRHP point [-89.56431899999997, 31.646619000000044] not used as origin.
- Flags: complex-campus, polygon-overlap-identity-by-layout, merged-footprint-flagged, other-6-buildings-flagged.

## Model

- Frame: u SW along Main Hall (library at +u south end), v SE (east facade +v); merged annex wing behind (v to 17) not modelled as Main Hall.
- Eave 4.2 m, total 5.6 m — 1-story Main Hall; raised library roof at south end; photo proportion.
- Palette: wall [0.58, 0.3, 0.22, 1], roof [0.38, 0.38, 0.4, 1], accent [0.82, 0.8, 0.72, 1],
  texture brick.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/2/2/3/2 = 2.40 HELD, footprintProblem merged (see `JUDGE.md`). Largest-discrepancy fix: Dark steel-sash/solar-screening glazing, larger near-continuous paired triples with continuous sill and head bands; library reverse-shed raised/strengthened with 3-part window wall; south entrance canopy on posts; covered walk along east facade (Section 7). Merged annex/other 6 campus buildings remain flagged, identity by layout only.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
