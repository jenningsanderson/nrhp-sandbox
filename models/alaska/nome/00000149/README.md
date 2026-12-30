---
nrhp_ref: 00000149
name: St. Joseph's Catholic Church, Old
state: alaska
county: Nome
city: Nome
address: Bering and Seppala Sts.
gers_id: 3c5f42bf-c420-498c-b45d-fcd972248331
status: finished
held_reason: null
lon: -165.4075965
lat: 64.49987825
eave_height_m: 7.6
total_height_m: 26.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000149.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000149.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000149
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  footprint_problem: none
  held_reason: null
  sculptor_agent: tranche-c sculptor
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -165.4075965
  lat: 64.49987825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a395d63a0cad64c0cbd53494ff1f5040d669ee320dad64c0135dbcc4fd1f504010c8cad409ad64c0de077b6efc1f5040def3b2dc08ad64c09680f33dfe1f5040a395d63a0cad64c0cbd53494ff1f5040
  bbox:
  - -165.40786743164062
  - 64.4997787475586
  - -165.40731811523438
  - 64.4999771118164
publishable: true
---

# 00000149 - St. Joseph's Catholic Church, Old

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photo. No generic generator, no photo textures.

## Evidence (nomination Section 7, read; Photos, viewed)

- "wood, Late Gothic Revival style building has beveled shiplap siding and a steep, gabled, cedar shingle roof. It measures 40 feet by 61 feet... finials, buttresses, and pointed glass windows"
- "tall bell tower and octagonal spire, topped by an 8 by 6 foot cross... reached a height of 88 feet"; "tower measures 12 by 12 feet and is set eight feet into the church's southwest corner. Four smaller octagonal spires are on each of the bell tower's corners"
- "main entry... through an ornate, arch-capped, double door in the bell tower"; front: "two, side-by-side doors... Above the double doors, centered in the gable wall is a twelve foot diameter, eight petal rose window"
- "left and right elevations... two attached buttresses placed on twenty foot centers with three arched windows centered in each bay"; rear sanctuary removed when moved 1946
- Photo p.1: white church, steep dark octagonal spire with cross and corner pinnacles, rose window in front gable, arched double doors, louvered tower windows

## Match decision

Candidate 3c5f42bf named 'St. Joseph's Church', 5.4 m from NRHP point, score 53.0, accepted. 21.7 x 13.5 m rectangle vs documented 40 x 61 ft (12.2 x 18.6 m) plus tower inset at corner: close fit. The newer St. Joseph Catholic Church 281 m away explicitly rejected.

## Stages

1. Massing: footprint-locked volumes/roof forms per Section 7 dimensions.
2. Openings/features: doors/windows and identity features named in evidence.
3. Materials/refinement: palette, trim/bands, chimneys/crosses. Candidate = stage 3.

## Palette / heights

White shiplap, dark cedar-shingle steep roof/spire, grey trim. Nave eave 7.6 m, ridge 12.4 m; tower 15.5 m, spire top 26.8 m (88 ft) + cross.

## Gaps

- Buttresses approximated as stepped piers; rose-window tracery approximated with disc+ring.
- Rear sanctuary (removed 1946) not modelled; rear wall plain per text.

## Judge reviews

Final independent judge 2026-12-30 (JUDGE.md): PASS, mean 4.0 (massing/openings/features/materials/footprint 4.5/3.5/4.0/4.0/4.0), footprintProblem `none`.
