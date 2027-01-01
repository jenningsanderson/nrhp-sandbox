---
nrhp_ref: 85001392
name: Blackley, George, House
state: utah
county: wasatch
city: Heber City
address: 421 E. 200 North
gers_id: 292e964f-60dd-41c4-9ca6-4166d0c85734
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.40607723333333
lat: 40.51052456666667
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001392
anchor:
  lon: -111.40607723333333
  lat: 40.51052456666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000055f3c1d7fcd95bc0677dca31594144400e164ed2fcd95bc0d774f3435b4144406c466172fed95bc0662fdb4e5b4144404effa380fed95bc09e40d829564144401463f437fcd95bc027c8be1a564144407987252ffcd95bc07fbf982d5941444055f3c1d7fcd95bc0677dca3159414440
  bbox:
  - -111.4061586
  - 40.5104402
  - -111.4060171
  - 40.510599
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001392 — Blackley, George, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1877-78 George Blackley House: 1.5-story frame central-passage Carpenter Gothic, gable roof, rectangular with 1.5-story rear T extension, drop siding, west facade symmetrical with central entrance between pairs of French doors, round-arch openings in pair of projecting second-floor gables over French doors, transom/sidelights, stained-glass-edged French doors, jigsaw bargeboards, south gable three-part projecting bay with second-story door above, decorative hood, porch spanning south side of rear extension. Photos p.1 viewed (southwest corner). Section 7 read.

## Match decision

Top candidate score 33.4 (<34), margin 7.0, 181 m2, 6.6 m; <=25 m rule size convergence. Identity held (score below bar).
Anchor = footprint ring vertex-mean (-111.40607723333333, 40.51052456666667),
never the NRHP point [-111.40605889599999, 40.51038145000007]. Footprint 181.1 m2,
dist 6.6 m, score 33.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.0 m. Eave 4.8/ridge 8.0 m 1.5-story Carpenter Gothic; Overture height 4.63 m corroborates eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Paired projecting west gables with round-arch openings, jigsaw bargeboard steps and finials; enlarged south three-part bay glazing with upper-door balcony rail; rear porch extended with columns/rail. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001392 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 3/5

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Rear T, French doors and projecting gables present, but round-arch gable openings, jigsaw bargeboards, south three-part bay with door above and rear porch read weakly.
footprintProblem: unsure-match

Fix instructions: Make paired projecting gables with round-arch openings, jigsaw bargeboard, south bay/upper door and rear-extension porch.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Paired projecting gables, French doors, south bay and rear porch read, but round-arch openings/jigsaw bargeboards are token vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; gable trim dots risk clutter; no floating features; silhouette good.
Justification: Clapboard palette correct; score below bar, identity unproven in cache, HELD.
