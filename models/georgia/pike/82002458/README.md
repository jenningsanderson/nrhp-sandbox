---
nrhp_ref: '82002458'
name: Strickland, R. F., Company
state: georgia
county: pike
city: Concord
address: Railroad and McLendon Sts.
gers_id: 767e4309-d524-445d-ae08-f26d38fa6561
overture_version: 2
status: finished
held_reason: null
lon: -84.4394342
lat: 33.09143592
eave_height_m: 8.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002458.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002458.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002458
sculpt: sculpt.py
anchor:
  lon: -84.4394342
  lat: 33.09143592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004441dfcc1e1c55c0caf0e9fbba8b40408fb57526231c55c0134dfb41b88b404055a69883201c55c0cb4f0537ad8b40404b21904b1c1c55c0418e9c3bb08b40404441dfcc1e1c55c0caf0e9fbba8b4040
  bbox:
  - -84.4396454
  - 33.0912236
  - -84.439227
  - 33.0916438
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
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

# 82002458 — Strickland, R. F., Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1907 two-story brick R.F. Strickland Co. store (principal building of complex; matched footprint only): two wood/plate-glass storefronts with diffusion glass, angled east-corner Concord Bank entrance under second-floor overhang on concrete-block post, original metal canopy, corbeled string course, segmental-arch 2/2 second-floor windows with keystones, row of porthole attic ventilators, brick cornice and parapet sign 'R.F. Strickland Co.' in slate letters. Photos 1+ viewed (front/north side, rear long wall).

## Match decision

Chosen GERS `767e4309-d524-445d-ae08-f26d38fa6561` v2, score 90.0, dist 0.0 m,
area 1038.3 m², sources OpenStreetMap, margin 61.5.
score 90.0 point-in-footprint, dist 0, area 1038.3 m2, margin 61.5; 27x40 m rectangle = store depth/front width, complex outbuildings not in footprint and not modelled.
Anchor = footprint ring vertex-mean (-84.43943420, 33.09143592), never the NRHP point
(-84.43944791099995, 33.091391473000044).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 23°),
   roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/clocks as
   documented; lettering/clock hands not modelled.

Heights eave 8.6 m / total 9.8 m. Eave 8.6m/parapet 9.8m from two-story commercial form and photos; no Overture height.
Palette WALL [0.55, 0.32, 0.25, 1] / ROOF [0.3, 0.3, 0.31, 1] / ACCENT [0.2, 0.22, 0.25, 1],
texture brick, from evidence above. Gaps/inference flagged in
held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text-only, as labelled) were the evidence.

## Judge reviews

# Judge review - 82002458 (Georgia j-ga11, independent judge, local only)

Scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: front composition is flattened: seven regular upper windows and a flat columned canopy against Photos 1-2 showing a raised central parapet sign, paired centre windows/portholes, sloped canopy without columns, and the angled Concord Bank corner entrance
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Evidence: nomination Section 7/description + photos from cache-ga11 (text-only where Photos PDF not digitized), candidate.gltf render via pipeline/render_gltf_png.py vs stage-1, README match decision. Independent judge j-ga11, separate from sculptor, LOCAL ONLY; sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Two-story brick store block with parapet, corbeled string course, plate-glass storefronts, canopy, segmental-arch upper windows, porthole attic ventilators and sign band are present in kind; red-brick palette is right. Against Photos 1-2 the sign is a blank dark band at eave level rather than the raised slate-letter parapet (lettering itself need not be modelled, the raised parapet form should), the bank entrance is a flat front door not the angled corner under the overhang on its concrete-block post, and long side/rear walls get a regular arched rhythm both floors where photos show smaller rectangular upper windows. Footprint fits the principal store (score 90, point-in, 1038.3 m2) but this is one building of a complex; warehouse/mule barn/gin are not modelled, hence one-of-several.
Regression/detail check: front windows/portholes regular, no dormers/chimneys invented, sign band present without fake lettering. Stage-3 canopy/string-course/sign additions are evidence-based; canopy columns are the undocumented complexity to remove.

## Re-judge rj-ga11 (independent re-judge, separate from sculptor/fixer, LOCAL ONLY)

Final scores: 4/4/4/4/3 = 3.80
Verdict: PASS
Largest discrepancy: front upper-window count/rhythm is slightly compressed vs Photo 1 and the canopy renders as segmented shed planes rather than one smooth metal canopy
footprintProblem: one-of-several

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Candidate.gltf verified byte-identical to rounds/stage-5.gltf; rendered candidate and stage-3 with pipeline/render_gltf_png.py and compared against nomination Section 7/photos cache-ga11 and stage-3 for regression. Sculpt.py not edited. Wall texture renders beige in the PNG renderer, so materials judged from sculpt palette/spec.

Stage-5 fix verified vs Photos 1-2: raised central parapet sign with stepped shoulders and slate sign zone (lettering correctly not modelled), paired taller centre windows/portholes, sloped column-free canopy, angled Concord Bank corner entrance with concrete-block post and second-floor overhang, smaller rectangular side upper windows. Two-story red-brick store, plate-glass storefronts, corbeled string course, porthole ventilators and parapet all read correctly. Footprint fits the principal store (score 90, point-in) but warehouse/mule barn/gin of the complex are not modelled, hence one-of-several at fit 3.

Regression/detail check: Regression vs stage-3: canopy columns removed, sign/canopy/corner changes are photo-based; windows/portholes regular, no dormers/chimneys/fake lettering invented.
