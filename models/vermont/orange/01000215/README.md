---
nrhp_ref: '01000215'
name: South Tunbridge Methodist Episcopal Church
state: vermont
county: Orange
city: Tunbridge
address: VT 110. 1/3 mi. N of Royalton town line
gers_id: 198fa3d6-bff0-4d97-8350-e152300dfee3
status: finished
held_reason: null
lon: -72.50155330000001
lat: 43.856757775
eave_height_m: 5.2
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000215.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000215.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000215
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  held_reason: null
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
sculpt: sculpt.py
anchor:
  lon: -72.50155330000001
  lat: 43.856757775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000077f700dd172052c031ed9bfbabed45402338899c192052c09c9d561baded4540406205091b2052c003eb387ea8ed454094217d49192052c02dfa545fa7ed454077f700dd172052c031ed9bfbabed4540
  bbox:
  - -72.5016501
  - 43.8566703
  - -72.5014565
  - 43.8568453
publishable: true
---

# 01000215 — South Tunbridge Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.40/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1833 Late Federal 1.5-story 3x3-bay brick church, American common bond, stone foundation, boxed cornice with partial returns, 8/12 gray slate roof, square hipped-roof clapboard belfry above east facade (Sec.7). Front (east): two 9-panel doors flanking central 6/6 windows main+second floor, windows over doors capped by elliptical green wooden fans with sunburst/diamond motif, larger fan in gable. Sides: three recessed 6/6 windows equidistant. Belfry louvered opening all sides except west, each fan-capped. Photos 1-4 viewed (front+side looking NW, rear, fan detail); community house to south is separate candidate, not modelled.

## Match decision

score 38.5, 1.5m from NRHP point, nearest; 3x4-bay community house candidate 2ec89641 (17.6m, 272m2) explicitly rejected as the 1920 community house south of church. Anchor = footprint ring vertex-mean (-72.50155330000001, 43.856757775), never
the NRHP point (-72.50159923299998, 43.856819991000066).
Footprint problem: none.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.2m,
   total 12.2m. Eave 5.2m, ridge 8.6m (8/12 slate), hipped belfry to 12.2m from photo proportions; Overture height 3.7m is below eave and not used.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 127576, sha256 f8be4cbb18ba0c5daa1bf3621fb7df4a332d382e71239fcc12ea76346ce8c761.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof
3.5, openings_bays 3.0, features 3.0,
materials_color 3.5, footprint_fit 4.0).
Largest discrepancy: Side windows are tall arched openings (1.1-3.9m) instead of recessed 6/6 sash with elliptical green fans, rear elevation is blank, and belfry louvered openings are put on all four sides although Sec.7 says all except west; green fans render as plain discs with no sunburst/diamond motif. Brick 3x3 massing, slate gable and hipped clapboard belfry otherwise match photos 1-4.
Identity: confident (score 38.5, 1.5m, nearest; community-house candidate rejected). Footprint problem: none.

Stage-5 changes, addressing that discrepancy first: Side tall arched openings replaced with recessed rectangular 6/6 sash (1.15-3.35 m) with green elliptical fan discs above and trim jambs/sills; rear (west) elevation now has its two documented windows without fans plus the full-height central brick chimney; belfry louvered opening removed from the west face (kept, fan-capped and louver-slatted, on the other three); front and gable green fans given sunburst rays and diamond centres, with the diamond iron plates flanking the attic fan.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (263526 bytes, sha256 a5c1d7d964a11036b1d9f3d6e31946f92fd4693ebd04c5efd5bd6f8b4c23866d).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
