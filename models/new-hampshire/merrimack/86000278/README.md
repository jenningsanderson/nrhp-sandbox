---
nrhp_ref: 86000278
name: Noyes, Jacob, Block
state: new-hampshire
county: merrimack
city: Suncook
address: 48 Glass St.
gers_id: 8bec239d-6036-4098-9bd6-afa45980cf63
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -71.4512295
lat: 43.130699
eave_height_m: 11.0
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000278
sculpt: sculpt.py
anchor:
  lon: -71.4512295
  lat: 43.130699
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008efba078dfdc51c03a8ceec5bc904540dfbf7971e2dc51c02ede3422bd9045404512bd8ce2dc51c0ad9bf7a4b8904540a60f5d50dfdc51c0e3f6706eb89045408efba078dfdc51c03a8ceec5bc904540
  bbox:
  - -71.4513275
  - 43.1306284
  - -71.45113
  - 43.1307719
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 8fd98dcf-421c-47dd-b654-50cd00ffeeaa
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000278 — Noyes, Jacob, Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

c.1865 Italianate brick block, 40ft square, 3 stories, shallow gable ridge N-S, bracketed cornice over corbeled brick, segmental-arch hoods over 2/2 windows; south Glass St facade 5 bays upper, 7 arched street bays with 3 entries/storefronts; east 4 bays upper, storefront+loading doors; north 5 bays with stair tower/porches; 4 stove chimneys. Photos viewed south/east.

## Match decision

Chosen 8bec239d score90 dist0 point-in-footprint area227m2 ~15x15m matching 40ft square text; confident.
Anchor = footprint ring vertex-mean (-71.4512295, 43.130699), never the NRHP point (-71.45121301599994, 43.13067724000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2x15.2 m frame (u at 177.4 deg), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, finials as documented; lettering not modelled.

Heights eave 11.0 m / total 11.8 m from nomination form and photo proportion.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge HELD 3.20): shallow gable replaced with documented flat roof + parapet and flat roof field; block modelled at documented 40ft (12.2m) square inside the larger ~15x16m footprint; north stair tower (flat-capped, within footprint) and two north porch decks with columns/rails added; chimneys inset from parapet corners (total height now 12.3m). Bay counts/regularity retained.

## Judge reviews

# Judge review — 86000278 Noyes, Jacob, Block
Judge agent: 139fbed8-256d-4b27-929e-574032580e0c
Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Replace the gable roof with the documented flat roof/parapet (Section 7: 'flat roofed...40 ft on each side') and add the north stair tower/porches.
footprintProblem: too-big
Section 7 explicitly: flat-roofed square box, 40 ft each side, 3 stories, bracketed cornice over corbeled brick, segmental-arch hoods; south 5 bays over 7 arched street bays, east 4 bays.
Model's bay counts, arched openings, storefront doors, cornice band/brackets and awnings track the photos well, and window regularity is clean.
But it roofs the block with a shallow gable the nomination contradicts, omits north stair tower/porches, and chimneys sit at roof corners.
Footprint ~15x16 m/227 m2 is materially larger than the documented 12.2 m square (~149 m2), so scale is inflated.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Section 7 says seemingly flat roof is actually a very shallow N-S gable; replace invented parapet/flat field with that shallow gable, and centre the shed-roof north stair tower with second-story-only porches.
footprintProblem: too-big
Mixed vs prior 3.20: documented 40 ft square scale and north tower/porches added, bay regularity retained, but flat-parapet silhouette is a regression against the full Section 7 text.
North tower is offset from centre bay with flat cap (documented shed roof) and model adds a ground-level porch deck not documented.
Footprint remains larger than documented block; model inset inside it is honest but fit only 3.
