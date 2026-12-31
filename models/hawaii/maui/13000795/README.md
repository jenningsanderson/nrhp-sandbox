---
nrhp_ref: 13000795
name: Ma'alaea General Store
state: hawaii
county: Maui
city: Wailuku
address: 132 Ma'alaea Rd.
gers_id: ad11e5e7-92f6-4123-9a8b-98946de68835
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -156.5116433
lat: 20.792255150000003
eave_height_m: 3.4
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000795.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000795.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000795
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 739971ce-923f-49bb-b736-c5f39e3deea4
  judge_agent: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
  fix_agent: 2f9b3629-368e-4f51-b300-581e83dbc870
  rejudge_agent: 8809c482-49cc-459d-8920-5d81735bc59b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.5116433
  lat: 20.792255150000003
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000064dbb3f85e9063c098947142d7ca3440523c7837609063c076cafed4d3ca34408852d6ca5f9063c03f181d35cbca34409af1118c5e9063c061e28fa2ceca344064dbb3f85e9063c098947142d7ca3440
  bbox:
  - -156.5117452
  - 20.7921632
  - -156.5115414
  - 20.7923471
publishable: false
---

# 13000795 - Ma'alaea General Store

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 3 exactly, with a
`FOOTPRINTS` literal carrying GERS ID, Overture version 1 and
lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the
nomination photos. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here.

Evidence label: Text Section 7 (continuation sheets 7-1 to 7-5) read; Photos PDF is a 1-page placeholder, photos viewed in Text PDF Figs. 27-30 (Photos #001-#004, south/west/north elevations).

## Evidence (nomination Section 7, read; photos, viewed)

- "five bays in width and five bays in depth, measures 38'-6\" in width and 30'-8\" in depth"; original 1910 store three bays, parapet/false front "removed in 1984"
- "recessed entry bay ... angled on both sides ... beneath a full-length shed roof that provides shade for a raised concrete lanai"; "paired single-light glazed storefronts, surmounted by paired two-light transoms"
- "finished in ... tongue and groove vertical board siding and covered with a gable roof of corrugated metal"; concrete knee wall 2'-5"; east wall three 3-light sash; west restaurant/kitchen/scullery additions, rear addition
- Photo #001: south front, gable end centre, long shed lanai on posts with knee braces, boarded storefronts; #003: dark west wall, lanai receding east

## Match decision

Point-in-footprint `ad11e5e7` (score 90, 262.0 m2, 16.9 x 15.5 m) chosen: main store 11.7 x 9.4 m plus west (restaurant) and rear additions fills the rectangle. Next candidate `fdf2c6a8` is named Maalaea Ebisu Kotohira Shrine - rejected by name. Warehouse/shed outbuildings (noncontributing) not in this footprint and not modelled.

## Stages

1. Massing: footprint-locked volumes and roof forms per Section 7/photos (see sculpt.py comments).
2. Openings/features: documented bay/window/door counts and identity features.
3. Materials/refinement: palette, bands/trim and signature details; candidate judged next by a separate agent.
5. Stage 5 fix (judge HELD 3.00): main store corrected to documented 11.7 x 9.4 m (was width/depth inverted); recessed angled entry bay with paired doors built into the front plane, flanked by paired glazed storefronts with paired transoms as regular boxes; west addition lowered to a plain shallow hip with dark west wall, west door/windows de-overlapped; cream vertical-board walls, rusty corrugated roof, stepped knee braces, east lanai lattice, wall panelization so openings render regular. Footprint/GERS and merged-footprint flag unchanged.

## Palette / heights

Eave 3.4 m / gable ridge 5.0 m from Photo #001 proportion; no Overture height. Wall/roof/accent colours in sculpt.py from photos and Section 7 materials.

## Gaps

- Parapet/false front (removed 1984) not modelled; storefronts modelled glazed though boarded in 2008 photos
- Interior, signage lettering not modelled; addition roof forms inferred from photos

## Judge reviews

# Judge review - 13000795 Ma'alaea General Store

Independent judge (did not sculpt this model). Judge id: 22116aa5-2b3f-445b-9e5f-928d12ab45b0
Date: 2026-12-30. Evidence: README.md, sculpt.py, render.png, nomination Section 7 and photos in .cache-nrhp-text/13000795.pdf / .cache-nrhp-photos/13000795.pdf (pages rendered to PNG and viewed; placeholder/invalid Photos PDFs noted in README where applicable). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Scores are massing/roof, openings/bays, features, materials/color, footprint fit, each /5 in 0.5 steps.

Final scores: 3.0/2.5/3.0/3.0/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Flat, unrecessed front with distorted storefront openings instead of the documented recessed angled entry bay flanked by paired glazed storefronts/transoms; the identity elevation does not read.

## Justification
- Massing/roof 3.0: one-storey gabled store, lower west addition and full-length south lanai shed are present and proportions are broadly store-like. But the main block is modelled 9.2 m wide (u) x 11.2 m deep against Section 7's 38'-6" x 30'-8" (11.7 x 9.4 m) five-bay store, so width/depth are effectively inverted; the west addition's u-axis gable makes a large cross-roof not evident in Photos #001-#003, where the west/restaurant mass is lower and plainer. Parapet/false front correctly absent (removed 1984).
- Openings/bays 2.5: counts are attempted (east three sash, front storefronts/transoms, west openings) but in render.png the openings render as dark triangular/bow-tie shapes, are partly hidden under an over-faceted lanai roof, and the west door at t=0.29 overlaps the t=0.22/0.36 window rhythm. No recessed, angled entry bay; entry is a flat door in the front plane, contradicting Section 7 and Photo #002.
- Features 3.0: lanai posts, knee-brace blocks, raised concrete lanai, knee-wall band, vents and entry step are present. Braces read as heavy black posts/blocks rather than the diagonal timber braces in the photos; no signage band (correctly gone with parapet), no lattice/gate at east end of lanai seen in Photo #001.
- Materials/color 3.0: beige walls/grey-brown roof are plausible at a glance, but photo walls are cream/white vertical board with a very dark brown west wall (Photo #003) and rusty corrugated-metal roofs; model uses one beige wall colour, a clapboard texture label for documented vertical tongue-and-groove, and no rust/dark-west differentiation.
- Footprint fit 3.5: point-in-footprint match is plausible and model u -8.2..8.2 / v -7.7..7.6 fills the 16.9 x 15.5 m merged rectangle. Held back because that rectangle merges store+additions, so filling it does not prove the internal main/addition split, which the inverted main-block proportions get wrong.
- Regression/detail: candidate.gltf hash-matches rounds/stage-3.gltf. Stage-3 bands/vents did not fix the stage-2 opening geometry; triangular window facets and segmented lanai-roof facets are a detail defect, not evidence-based complexity. Fix first: recess/angle the entry, make storefronts regular rectangles with paired transoms, correct main-block width/depth, simplify lanai roof plane.

Ship with quality noted per SKILL.md; HELD here means below the pass bar and queued for another fix round, not withheld.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.5/3.0/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Recessed angled entry and paired storefronts/transoms are now coded as regular boxes and main block is corrected to documented 11.7 x 9.4 m, but in render.png the identity front still does not read under the segmented lanai shed and east sash still render as dark bow-tie shapes; west addition reads as a second large hip roof rather than the lower plainer restaurant mass.
Regression check: candidate.gltf hash-matches rounds/stage-5.gltf (c0c462c8...), differs from stage-3; no new silhouette regression beyond the pre-existing faceted lanai shed / merged-roof reading, and knee braces, east lattice, cream vertical-board and rusty roof improve materials/features. Below pass bar on mean (3.40 < 3.5); ship with quality noted, queued for another round.
