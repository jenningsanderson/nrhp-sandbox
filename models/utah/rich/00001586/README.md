---
nrhp_ref: 00001586
name: Woodruff Stake House
state: utah
county: rich
city: Woodruff
address: 50 South Main
gers_id: ec24c179-096d-453a-96de-0a7136fe39ad
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.16259818750001
lat: 41.522900199999995
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001586
anchor:
  lon: -111.16259818750001
  lat: 41.522900199999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005a6d591968ca5bc039fa4e82edc244405a6d591968ca5bc0ce77a686ecc24440d130c6d166ca5bc0ce77a686ecc244409c9031d266ca5bc0d8898164f0c244405a6d591968ca5bc0d8898164f0c244405a6d591968ca5bc0eb28bd25efc2444024f83a0469ca5bc0eb28bd25efc2444024f83a0469ca5bc039fa4e82edc244405a6d591968ca5bc039fa4e82edc24440
  bbox:
  - -111.1626597
  - 41.5228432
  - -111.1625256
  - 41.5229612
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001586 — Woodruff Stake House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Woodruff Stake House (1900-1901), temple-form brick building facing west: two-story central section with gable end to street, flanking one-story wings, symmetrical facade, segmental arches over windows, fieldstone foundation, mirrored door/window in wings (doors enclosed 1950s, Victorian porches removed), rear open porch. Photos pp.1-6 viewed. WPA outhouse NE not modelled.

## Match decision

Top candidate ec24c179 score 39.5, dist 0.5 m, 111 m2 T-plan (west central stem + east N-S bar) convergent with temple-form central section + flanking wings; margin 14.9 over 233 m2 neighbour 15.4 m away. Accepted.
Anchor = footprint ring vertex-mean (-111.16259818750001, 41.522900199999995),
never the NRHP point [-111.16255085399996, 41.522965749000036]. Footprint 110.6 m2,
dist 0.5 m, score 39.5, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.2 m. Eave 6.0 m / total 8.2 m from nomination description + photo proportion; Overture height None not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Temple-form west facade made symmetrical: paired rectangular (segmental-arch) windows both floors in the central gable section plus gable light; mirrored wing bays (enclosed door toward centre, arched window outward, each wing); brick with fieldstone T-plan plinth; wing chimney retained as evidenced in the photo but seated on the wing ridge; stray engaged column removed; subordinate rear porch added below wing eaves.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Woodruff Stake House (00001586)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 3/5

Final scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: Temple-form symmetry is not readable: a low wing blocks the front, a chimney sits on a wing, and the central two-story gable-to-street section lacks its paired rectangular windows and flanking mirrored wing door/window bays.
footprintProblem: none

## Fix instructions

Orient/present the symmetrical west facade: two-story central gable-end section flanked by equal one-story wings; remove or evidence the wing chimney; add paired central windows and mirrored segmental-arched wing openings (enclosed doors noted); recolour brick with fieldstone foundation instead of pale beige; keep rear porch subordinate.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Temple-form symmetry is still not readable in render: central gable section and flanking wings merge into one long brick block, mirrored wing door/window bays are sparse/sharded, and rear porch canopy reads as an unrelated awning.
footprintProblem: none
Regression check: Improved vs stage-3 (brick, stray column/chimney gone, paired openings); no silhouette regression, but wing-bay regularity remains weak.
