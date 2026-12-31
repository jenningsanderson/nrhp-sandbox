---
nrhp_ref: '87000774'
name: Murray Masonic Hall
state: idaho
county: shoshone
city: Murray
address: Main St. between Second and Third
gers_id: 66791db1-8a18-4307-a75e-8bc31704b2aa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.85770741666666
lat: 47.62652835
eave_height_m: 7.6
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000774.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000774.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000774
sculpt: sculpt.py
anchor:
  lon: -115.85770741666666
  lat: 47.62652835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000020a9cf1fe4f65cc0930d5afe32d047401edfde35e8f65cc07464405134d047407dcd72d9e8f65cc0526cbbbf30d047400454ddc8e1f65cc0599187742ed047405150e50fe1f65cc05dcc858032d047400234000ae4f65cc0e090fc7733d0474020a9cf1fe4f65cc0930d5afe32d04740
  bbox:
  - -115.857962
  - 47.6264177
  - -115.8574867
  - 47.6265966
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000774 — Murray Masonic Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: medium (top score, merged row footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-a-half-story frame Masonic hall, rectangular 24x36 ft (7.3x11.0 m), south side of Main St east of Bedroom Gold Mine Bar, separated ~3 ft, board walkway. Gable roof narrow eaves, metal roofing. Front: first story four uneven bays, pilasters, pent roof on curvilinear brackets, narrow left stair doorway (boarded, transom), two glazed bays flanking main entrance; upper facade four evenly spaced 2/2 sash with keystone lintels, smaller segmentally-arched attic window center, shiplap, false front incorporating gable peak, five pairs brackets under shallow cornice. Photo view from NW: dark hall beside white gabled neighbor.

## Match decision

Chosen 66791db1 v2 (score 34.7, 5.3 m) top candidate, but it is a merged 33.4x14.2 m row footprint; historic hall inset at documented 7.3x11.0 m at the east end nearest the NRHP point, remainder demoted low (merged flagged, do not overscale). Rejected 8af2711b (34.3x15.4 m block east, neighbor row) and small 4106c112.
Anchor = footprint ring vertex-mean (-115.85770741666666, 47.62652835), never the NRHP point
(-115.85744186799997, 47.62657782300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.3x11.0 m model on footprint axes (u at -13°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 10.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.85, 0.8, 0.7, 1], roof [0.4, 0.38, 0.36, 1], accent [0.45, 0.35, 0.25, 1], texture wood.
Gaps: East-end placement within merged row inferred from NRHP point at its east edge; neighbor mass is demoted placeholder only. Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (2026-12-30)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so documented wall colour reads without texture, floating elements seated, merged/complex/unsure models kept inset at documented scale; FOOTPRINTS/anchor unchanged. Merged cap honest: hall inset at documented scale and now dark shiplap (photo) against articulated demoted remainder - white gabled neighbour segment plus low inset far row bays with pilasters/windows, no blank shed block. False front with gable-peak triangle and attic arch integrated, keystone lintels, pilasters, pent roof/brackets and board walkway added/seated. Stage-5 = candidate, verified no-arg run; `rounds/stage-5.gltf` is the candidate copy. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Independent judge — 87000774

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged row footprint: documented 7.3x11.0m hall inset at east end, but the 25.5m demoted remainder is a huge blank shed block dominating every rotation and is not the white gabled neighbour in the photo.
footprintProblem: merged

Front four upper 2/2 sash, attic arch, glazed bays, pent roof/brackets and cornice are present, but false-front/gable integration is weak and light shiplap contradicts the dark hall in the photo.

## Final independent re-judge — stage-5

Independent critical judge (did not sculpt this model). Rendered
rounds/stage-5.gltf in 4 rotations (az0/90/180/270) and compared against
nomination Section 7 text and Photos sheet in cache-tranche2-5, plus the
match record in README.md; regression-checked against the stage-3 scores
above. Painter ordering in the renderer clips some openings, so openings
were cross-checked against geometry calls and materials against sculpt.py
palette/material assignments. Pass bar: mean>=3.5, no category<3,
footprint>=3; merged/complex/unsure/identity footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Merged 33.4m row footprint: the documented 7.3x11.0m hall is inset at the east end and the articulated demoted remainder (white neighbour segment plus low far row) still dominates rotations and does not reproduce the tall white gabled neighbour in the photo; false-front/gable integration remains weak.
footprintProblem: too-big

Regression check vs stage-3 (3.00): flat. Dark shiplap hall, four upper sash with keystone lintels, attic arch, glazed bays, pent roof/brackets and board walkway are correct, but the neighbour massing is hip-like and low.
