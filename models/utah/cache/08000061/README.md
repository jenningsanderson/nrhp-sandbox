---
nrhp_ref: 08000061
name: Whitney, James F. & Mary Jane, House
state: utah
county: cache
city: Mendon
address: 195 W. 100 North
gers_id: 7f75bf1f-c246-4ee3-b8fc-14e00c5bd84b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9814674
lat: 41.71038725
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000061
anchor:
  lon: -111.9814674
  lat: 41.71038725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000609ad832cffe5bc02050ec57f0da44407d93a641d1fe5bc0ba70d696f0da44402af16f86d1fe5bc0b1ee6998ebda44400df8a177cffe5bc016ce7f59ebda4440609ad832cffe5bc02050ec57f0da4440
  bbox:
  - -111.9815384
  - 41.7103073
  - -111.9813964
  - 41.7104672
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000061 — Whitney, James F. & Mary Jane, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

1891-98 1.5-story Victorian Eclectic red-brick central-block-with-projecting-bays cottage stone foundation, multiple-gable asphalt roof, asymmetrical recessed side entrance, two octagonal bays south+east one square bay west, yellow brick water table, segmental-arched hoods, porches heavy lathe-turned posts elaborate scroll/spindle/sunburst frieze, gable walls fish-scale shingles green, one corbelled chimney, 1,388 sq ft main floor. Photos PDF undigitized; text only.

## Match decision

Nearest candidate 8.8 m, score 31.2 (<34), margin 27.4; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Anchor = footprint ring vertex-mean (-111.9814674, 41.71038725),
never the NRHP point [-111.98161173499994, 41.71037709600006]. Footprint 177.0 m2,
dist 8.8 m, score 31.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.6 m. 1.5-story; eave 4.8/ridge 8.6 inferred; Overture h 3.20 ML low. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Porch on heavy turned posts with capitals, trim frieze with green sunburst disc and spindle rail, yellow trim water table (was dark accent), segmental trim hoods, octagonal/square bay caps, green fish-scale gable disc.

Could not fix: Identity held and Photos undigitized; frieze/hood detail unverifiable.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [13.5, 9.1, 20.4] m, ymax 9.1 m,
1294 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 08000061 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; identity-held — HELD. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held and undigitized: octagonal/square bays present but elaborate porch frieze (scrolls/spindles/sunburst), segmental hoods and yellow water table (modelled dark) unverifiable/wrong colour.
footprintProblem: unsure-match
Fix instructions: Confirm identity/photos; then porch on heavy turned posts with sunburst frieze, yellow-brick water table, segmental-arched hoods, fish-scale green gables.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 216 -> stage2 580 -> stage3 840 (monotonic detail add, no stage-4 geometry change by judge). Bbox [13.2, 9.1, 20.1] m (x/y/z), ymax 9.1 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Identity held and Photos PDF undigitized; elaborate porch frieze/segmental hoods are unverifiable and green glazing is overdone.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 840 -> stage5 1294; bbox [13.5, 9.1, 20.4] m (x/y/z), ymax 9.1 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.22, 0.4, 0.3]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Octagonal/square bays, turned porch posts, frieze/sunburst and yellow water table follow Section 7, but identity/undigitized stays HELD.
