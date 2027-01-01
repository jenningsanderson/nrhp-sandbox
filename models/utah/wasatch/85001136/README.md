---
nrhp_ref: 85001136
name: Stewart, Barnard J., Ranch House
state: utah
county: wasatch
city: Woodland
address: Off UT 35
gers_id: eea30fd5-d096-4e50-9bb4-ef75bdbbb4dc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.13348795
lat: 40.566853125
eave_height_m: 4.8
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001136
anchor:
  lon: -111.13348795
  lat: 40.566853125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dd3532d989c85bc01cb1bbe58f4844407795ffda8bc85bc0e6df788890484440a09ee3488cc85bc0c4712a638d484440073f16478ac85bc08e0244c18c484440dd3532d989c85bc01cb1bbe58f484440
  bbox:
  - -111.1335623
  - 40.5667955
  - -111.1334136
  - 40.5669108
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001136 — Stewart, Barnard J., Ranch House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1911 Barnard J. Stewart Ranch House: 1.5-story log house, modified hip roof broken near top to gently sloping cap, stone foundation, verandah porch wrapping two sides (shed roof east, open south), shed-roof dormers centered on south and north slopes, flagpole on roof, cobblestone railing wall with concrete coping, tapered cobblestone porch columns, facade central doorway flanked by two large three-part windows with small square panes above, large cobblestone chimneys east and west. Photos p.1 viewed (south facade). Section 7 read.

## Match decision

Nearest house-sized candidate eea30fd5 (115 m2, 13x13 m, 34.0 m, score 6.0); next is 27 m2 outbuilding. Size/form convergence for log house + wrap porch; identity held (distance >25 m, score below bar).
Anchor = footprint ring vertex-mean (-111.13348795, 40.566853125),
never the NRHP point [-111.13315202099994, 40.56668697400005]. Footprint 114.6 m2,
dist 34.0 m, score 6.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.8 m. Eave 4.8/cap 7.8 m 1.5-story modified hip; Overture height 5.85 m is roof mean.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Simplified modified-hip cap (removed overcomplicated second cap), cobblestone verandah railing/coping and east verandah columns, three-part facade windows with small square pane divisions. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85001136 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 4/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Wrap verandah, cobblestone columns/chimneys, dormers and flagpole read, but modified-hip cap is overcomplicated and trace is 34 m away with score below bar.
footprintProblem: unsure-match

Fix instructions: Confirm trace, simplify broken-hip cap, cobblestone railing/coping, three-part facade windows with small square panes.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Wrap verandah, cobblestone columns/railing and dormers read, but chimneys are oversize and modified-hip cap is flattened vs photo.
footprintProblem: unsure-match
Regression check: Windows regular; verandah roofs overlap; no floating features; chimney silhouette exaggerated.
Justification: Log palette but clapboard texture; trace 34 m away identity unproven, footprint fit below bar.
