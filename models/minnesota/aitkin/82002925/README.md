---
nrhp_ref: '82002925'
name: Casey, Patrick, House
state: minnesota
county: aitkin
city: Aitkin
address: 4th St. SE and 2nd Ave.
gers_id: 17ec30dd-aed0-4efb-9c56-5239f4260375
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.7035597
lat: 46.52655618
eave_height_m: 7.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002925.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002925.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002925
sculpt: sculpt.py
anchor:
  lon: -93.7035597
  lat: 46.52655618
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000511ac5cd046d57c03061d97168434740c0643e7b096d57c0a7abe05c68434740fb09c270096d57c05c2041f1634347408cbf48c3046d57c05016630564434740511ac5cd046d57c03061d97168434740
  bbox:
  - -93.7037037
  - 46.5264875
  - -93.7034157
  - 46.5266249
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002925 — Casey, Patrick, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1901 Patrick Casey House Queen Anne/Classic Revival: 2.5-storey clapboard, raised stone foundation, steep cross-gable roof/gable returns/bracketed cornice, three attenuated brick chimneys south, flared 2nd level narrow clapboard/dentil moulding, wraparound porch S/W(front)/N with dentil cornice, turned balustrade, Tuscan columns, lattice skirting, pedimented front portal/fretwork, small polygonal 2nd-storey porch above, arched attic gable windows/keystones, north oriel/stained-glass fanlight. Photo viewed. Carriage house behind not modelled.

## Match decision

chosen candidate idx0 score 32.5 dist 7.5m area 328.4m2 margin_vs_other 9.8 sources OpenStreetMap,Microsoft ML Buildings name=None; footprint 22.1x15.2m at 0deg. Anchor = footprint ring vertex-mean (-93.70355970, 46.52655618), never the NRHP point [-93.70379957299997, 46.52654642400006].
Identity: identity_held: score 32.5 nearest 7.5m at 4th/2nd corner, assumptive <=25m road match, awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 22.1×15.2 m on footprint axes (u at 0°, centre offset 0.0,0.0), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 7.4 m / total 11.6 m from nomination form and photo proportion.
Palette wall [0.9, 0.88, 0.82, 1] roof [0.38, 0.36, 0.34, 1] accent [0.55, 0.48, 0.38, 1] texture clapboard.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002925 (mn17j, independent judge, not sculptor)

Scores: 3.5/2.5/3.5/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: windows are placed on the footprint-bbox segments while the walls are inset 2m for the porch, so openings float off the facades (visible in render, incl. attic arches)
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Massing/features are ambitious and mostly documented: steep cross-gable roof, wraparound porch on three sides with columns/rail/lattice-level deck, pedimented portal, polygonal upper porch, three south chimneys, north oriel, flared-level band, white clapboard. But the opening layer is detached from the inset walls, porch dentil/Tuscan detail is simplified to slabs, and gable returns/bracketed cornice/fretwork/stained glass are absent. Match is assumptive (score 32.5, nearest 7.5m, margin 9.8, road-corner) - plausible for a large house footprint (328.4m2) but not confirmed; carriage house correctly not modelled.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
