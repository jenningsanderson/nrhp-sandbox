---
nrhp_ref: 80003984
name: Fisher, David, House
state: utah
county: wasatch
city: Heber City
address: 125 E. 400 South
gers_id: 6403a758-3b2f-42e3-b900-b5414b0ccb10
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.41138975
lat: 40.50201045
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003984.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003984.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003984
anchor:
  lon: -111.41138975
  lat: 40.50201045
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c3a9c59654da5bc08c0bac883f404440be93050253da5bc027d0717f3f40444076b691fc52da5bc0fc30e7be41404440f3a6c75b53da5bc026b094c041404440170a7d5553da5bc0905a176d44404440b02193e755da5bc072135a7b444044408dbedded55da5bc09d28aecf414044407bcc519154da5bc0ccac4ac741404440c3a9c59654da5bc08c0bac883f404440
  bbox:
  - -111.4114947
  - 40.5019378
  - -111.4113151
  - 40.5020899
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003984 — Fisher, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1892 David Fisher House: 1.5-story brick Queen Anne, irregular plan/massing, bell-cast hip roof broken by half-octagonal roof over left bay and bell-cast pyramidal roof over right rectangular bay projecting at 45 degrees, porch with simplified Eastlake turned columns/knobs/spindle bands, enclosed west porch in white clapboard, rectangular dormer on east front bay, garage south connected by covered walkway (garage NOT modelled). Photos p.1 viewed (south side facing north, front porch). Section 7 read.

## Match decision

Top candidate score 38.1, margin 5.1 over 260 m2 north neighbour, 182 m2, 1.9 m; identity held (close second candidate).
Anchor = footprint ring vertex-mean (-111.41138975, 40.50201045),
never the NRHP point [-111.41131958599999, 40.502074726000046]. Footprint 181.7 m2,
dist 1.9 m, score 38.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6/ridge 7.6 m 1.5-story bell-cast hip; Overture height 4.64 m corroborates eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Broke single slab into bell-cast layered hip plus distinct half-octagonal and square pyramidal bay roofs; house inset in trace, bays/porch project clear with Eastlake columns/spindle band, dormer raised clear of roof. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 80003984 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 2/3/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Bell-cast hip becomes a single slab swallowing both bays and porch; half-octagonal and 45-degree pyramidal bay roofs and dormer do not read.
footprintProblem: unsure-match

Fix instructions: Break roof into bell-cast hip plus distinct bay roofs, project bays/porch with Eastlake columns/spindle bands, raise dormer clear of roof.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Bell-cast hip still swallows bays/porch in render; half-octagon and 45-degree pyramidal bay roofs and dormer do not clearly read vs photo.
footprintProblem: unsure-match
Regression check: Roof planes overlap bays; windows regular; no floating features; silhouette slab-hipped.
Justification: Brick palette correct; close-second candidate identity unproven, footprint fit below bar.
