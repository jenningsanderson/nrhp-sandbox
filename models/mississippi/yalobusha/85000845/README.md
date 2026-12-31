---
nrhp_ref: '85000845'
name: US Post Office--Water Valley
state: mississippi
county: yalobusha
city: Water Valley
address: 501 Main Street, North
gers_id: 894a9221-4e55-4e8f-9ab8-31f4095c607f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.6316518875
lat: 34.153911225
eave_height_m: 6.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000845.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000845.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000845
sculpt: sculpt.py
anchor:
  lon: -89.6316518875
  lat: 34.153911225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000932e47d96c6856c06a696e85b013414028ee1dda6c6856c0ca5d3a9caf134140778368ad686856c0fae1d693af13414024850daa686856c0330285d5b31341403ae6e1a96c6856c0037ee8ddb3134140cea5b8aa6c6856c010ea2285b2134140100874266d6856c0a5a9f985b213414045a808266d6856c0ec55bf2db3134140bc79aa436e6856c015d56c2fb31341405c5a68426e6856c0ebd9bd26b5134140702dee9a6b6856c0d99cde20b5134140100eac996b6856c07fef80fcb6134140b5858cec6f6856c04f6be404b713414014a5ceed6f6856c0dfa1cd16b51341409ebc23be6e6856c0b5222015b5134140f1ba7ec16e6856c0bd67c988b0134140932e47d96c6856c06a696e85b0134140
  bbox:
  - -89.6318316
  - 34.1537957
  - -89.6313882
  - 34.1540228
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8a5f2730-b4a3-4189-8933-4f020253fc22
  judge_agent: ecd13cde-00d0-4a63-8a4f-e7a083d9f32e
  fix_agent: bcf5f79b-973b-43d2-9e27-d7bb47893fe1
  rejudge_agent: b0db5e79-a49f-4dca-bd5f-1823443cb1b5
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000845 — US Post Office--Water Valley

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing),
`stage-2.gltf` (openings/features), `stage-3.gltf` (materials/refinement
candidate; no stage-4, judge gate). Stage-5 = candidate (stage-3 was the judged candidate), verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-31.
Rendered with `pipeline/render_gltf_png.py` and compared with the
nomination photos. **Sculptor only — held awaiting independent judge;
no score claimed.**

## Evidence

- 1924-25 white stucco/painted-brick Neoclassical post office, 1.5-2 stories, partial basement, flat composition roof with parapet, east street facade 3 bays window-door-window, 12/12 windows in recessed arches, outsized Palladian central bay with arched multi-light transom, lanterns, granite steps (Section 7).
- Stepped massing with lower rear wing, mailing platform/ramp rear added 1969; parcel west side of Main St. north of Church St., 135 ft along Main x 140 ft deep. Photos confirm facade and stepped side massing.
- NRHP record address "2322 Main St." and point appear wrong; MDAH gives 501 Main Street, North, element #53 in Water Valley Main Street HD (same tranche district).

## Match decision

- GERS `894a9221-4e55-4e8f-9ab8-31f4095c607f` (Overture 2026-12-16.0, version 4,
  sources ['Microsoft ML Buildings'], score None, dist None m,
  area None m2, ML height 3.5968832969665527).
- candidates near wrong NRHP point (about 370 m SW) rejected. Chosen footprint 894a9221 at 501 N. Main / just north of Church St. (parcel frontage check), east edge on Main St. west side; ML footprint merged with neighbours north/west - PO block (14.4 m wide x 22.5 m deep) modelled within it, merged remainder flagged. Also claimed by district 12000158.
- Anchor (-89.63165189, 34.15391123) = footprint ring vertex-mean;
  NRHP point [-89.63532548899997, 34.152761697000074] not used as origin.
- Flags: nrhp-point-wrong-reassigned, wrong-nearest-rejected, merged-footprint-flagged, also-in-district-12000158.

## Model

- Frame: u south along east facade, v east (front +v to Main St.); PO block within merged ML footprint, rest flagged.
- Eave 6.4 m, total 7.2 m — 1.5-2 stories, flat roof behind parapet; photo proportion.
- Palette: wall [0.9, 0.88, 0.82, 1], roof [0.4, 0.39, 0.38, 1], accent [0.3, 0.34, 0.38, 1],
  texture stucco.
- Stage 1 footprint lock + massing; stage 2 openings/features;
  stage 3 materials/refinement. Uncertainty labelled above, not smoothed.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix (2026-12-31)

Independent judge: 3/3/3/4/2 = 3.00 HELD, footprintProblem merged (see `JUDGE.md`). Largest-discrepancy fix: Front windows separated into tall lower arch + small upper window; side windows rectangular (lower+upper) as photographed; rear wing narrowed to PO-only outline within merged footprint. Merged GERS and district duplicate claim remain flagged; anchor unverified.
Regression/detail pass done against stage-3; no complexity added without evidence.
`rounds/stage-5.gltf` saved; candidate == stage-5 verified by rebuild
(`rm candidate.gltf && uv run python sculpt.py`, exit 0) and hash comparison,
rendered with `pipeline/render_gltf_png.py` and compared with stage-3 render.
Held awaiting independent re-judge; no new score claimed.
