---
nrhp_ref: '82002928'
name: Bethelhem Lutheran Church
state: minnesota
county: aitkin
city: Aitkin
address: Off Co. Hwy. 12
gers_id: 58efa108-266e-4b8e-9a11-37676f7ae82d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -93.61663434
lat: 46.4760723
eave_height_m: 4.6
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002928.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002928.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002928
sculpt: sculpt.py
anchor:
  lon: -93.61663434
  lat: 46.4760723
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000f964c570756757c026b1ff95f03c474041423976756757c0721afdc3f13c474005f63d8f766757c00ddfc2baf13c4740bd74eed1766757c0e9787187f23c47405e6919a9776757c0ef7d607df23c4740e04735ec776757c00ddfc2baf13c47408dbc0743786757c04fa03eb8f13c4740b724ac32786757c0804af0e1ed3c474040f44993776757c0fdc7f8e6ed3c47402296838f776757c010f16a14ed3c4740bd5de5bf766757c0b6ed201bed3c4740dbbbabc3766757c098bad001ee3c47401d97cc0c766757c0aaf7af07ee3c4740ac51b417766757c014742090f03c4740f964c570756757c026b1ff95f03c4740
  bbox:
  - -93.6167152
  - 46.4759851
  - -93.616543
  - 46.4761514
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002928 — Bethelhem Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1897 Swedish Evangelical Lutheran Bethlehem Church: rectangular clapboard, stone foundation, steep gable roof/chimney west, double-hung pointed-upper-sash windows evenly E/W, semipolygonal rear apse, extended square tower/louvered belfry/octagonal spire/cross, double-door arched transom at tower base, large circular window above entrance, decorative shingles tower upper, c.1938 gable kitchen east. Photo viewed. Fellowship hall separate footprint not modelled.

## Match decision

chosen candidate idx0 score 111.8 dist 0.0m area 165.9m2 margin_vs_other 65.0 sources OpenStreetMap name=Bethlehem Lutheran Church ELCA; footprint 18.4x13.2m at 90deg. Anchor = footprint ring vertex-mean (-93.61663434, 46.47607230), never the NRHP point [-93.61658693599998, 46.47610984000005].
Identity: awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.4×13.2 m on footprint axes (u at 90°, centre offset -0.45,-0.4), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 4.6 m / total 13.5 m from nomination form and photo proportion.
Palette wall [0.92, 0.9, 0.84, 1] roof [0.4, 0.38, 0.36, 1] accent [0.55, 0.45, 0.35, 1] texture clapboard.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 82002928 (mn17j, independent judge, not sculptor)

Scores: 4/2/3.5/4/4 = 3.50
Verdict: HELD
Largest discrepancy: nave gothic windows are placed on the bbox segments (v=+/-6.6m) while nave walls are at v=+/-3.4m, so they float ~3m off the building
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Silhouette is the best in the tranche: steep gable nave, extended square tower with octagonal (8-seg cone) spire and cross, large circular window and arched double door at tower base, semipolygonal rear apse, east kitchen addition, west chimney, white clapboard. But the evenly spaced pointed-sash side windows are detached from the walls, belfry louvers are absent (spire sits directly on the tower with only a decorative-shingle band), and tower gothic openings are on the bbox segment too. Named footprint score 111.8 - footprint itself fits.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
