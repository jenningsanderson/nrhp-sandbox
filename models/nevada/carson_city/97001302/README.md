---
nrhp_ref: 97001302
name: Belknap House
state: nevada
county: carson_city
city: Carson City
address: 1206 N. Nevada St.
gers_id: 8b65ed74-bcf5-4b91-9780-cb5889eee53f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.7689017
lat: 39.1689839375
eave_height_m: 5.9
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001302.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001302.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001302
anchor:
  lon: -119.7689017
  lat: 39.1689839375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000006d53e17437f15dc05a91e22da19543403210ba3a36f15dc0e346db42a1954340e4164e2d36f15dc04f31186d9f954340fd8c66c034f15dc0c0a442869f954340b5c6fbcc34f15dc07e0ba139a1954340d36c794034f15dc0e346db42a1954340b625bc4e34f15dc0e2cad93ba3954340ba4c4d8237f15dc0eea6a503a39543406d53e17437f15dc05a91e22da1954340
  bbox:
  - -119.769013
  - 39.1689278
  - -119.7688142
  - 39.169044
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c9a7ad8e-e6b2-4627-b8f6-34aea759fed4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001302 — Belknap House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending
independent re-judge (stage-4 was the judge gate on stage-3, no model).

## Evidence

Belknap House, 1206 N Nevada (1875, W wing c.1890). NPS Text Section 7 + Photos viewed. Two-story wood frame shiplap, concave second-level mansard roof arched hooded dormers, sandstone block foundation, four risers to porch/first level, one-story porch primary facade four bracketed posts arched brackets, ribboned decorative arched vergeboard below porch cornice, front door offset + two 2/2 double-hung first level symmetrical, two rectangular bay windows S facade, 1/1 fenestration + 2/2 on 1875 structure, one-level W wing gabled roof mirroring materials, two dormers symmetrically each mansard elevation. Garages W + fallout shelter separate, NOT modelled.

## Match decision

Assumptive flagged: top score 27.0, dist 13.0 m (<=25 m), margin 1.5 over a85169d9 N (268 m2) - adjacent-house ambiguity flag; chosen 154 m2 ML footprint at NRHP point latitude. Anchor unverified.
Anchor = footprint ring vertex-mean (-119.7689017, 39.1689839375),
never the NRHP point [-119.76890978399996, 39.16915787500005]. Footprint 153.5 m2,
dist 13.0 m, score 27.0, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

4. Judge gate (stage-3): HELD, see JUDGE.md.
5. Stage-5 fix: Arched hooded dormers two per mansard elevation (8 total), ribbon vergeboard scallops + porch cornice/bracket blocks/rails, S rectangular bays detailed with bands, W wing junction band. Footprint margin flag kept.

Heights: eave 5.9 m, total 8.9 m. Eave 5.9 m / mansard total 8.9 m photo proportion; Overture 5.40 m ML close to eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 97001302 Belknap House

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-2 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Concave mansard/arched dormers present but porch ribbon vergeboard, S rectangular bays and W wing junction simplified; adjacent-house ambiguity margin 1.5.
footprintProblem: assumptive

## Assessment
Two-story shiplap mansard house, dormers each elevation, porch posts and 154 m2 footprint broadly match photos.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Detail arched dormer hoods/vergeboard/bays, verify chosen ML footprint vs N neighbour.

## Stage-5 fix (fix agent, same-agent regression check — not a re-judge)
Arched hooded dormers two per mansard elevation (8 total), ribbon vergeboard scallops + porch cornice/bracket blocks/rails, S rectangular bays detailed with bands, W wing junction band. Footprint margin flag kept.
Regression/detail check vs stage-3 render: openings remain regular
rectangles/arches in documented bay rhythm, no overlapping irregular
windows added; silhouette features checked against Section 7/photos
above; complexity added only where judge fix instructions/evidence
call for it. Candidate = rounds/stage-5.gltf, pending independent
re-judge; no new scores claimed.

## Independent re-judge (stage-5) — 2026-12-30

Independent re-judge (did not sculpt, judge, or fix this model). Compared
rounds/stage-5.gltf render (pipeline/render_gltf_png.py; candidate.gltf
verified byte-identical to stage-5, stage-5 differs from stage-3) against
nomination photos and Section 7 evidence in cache-tranche2-2 and README
match data. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no
category<3, footprint>=3.

Re-Judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Arched dormers, ribbon vergeboard, porch detail and S bays added, but concave mansard still reads hip-like and dormers boxy rather than arched-hooded; adjacent-house ambiguity margin 1.5, anchor unverified.
footprintProblem: assumptive

Assessment: Two-story shiplap mansard house, dormers each elevation, four-post porch, S bays, W wing and 154 m2 footprint broadly match photos.
Regression/detail check: stage-5 vs stage-3 — openings remain regular
rectangles/arches in documented bay rhythm except X-textured glass panels
noted above; no new overlapping irregular bays; silhouette details
(chimneys/dormers/tower/porch) checked against Section 7/photos, with
discrepancies in Largest discrepancy. Unseen elevations remain inferred.
