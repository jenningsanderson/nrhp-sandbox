---
nrhp_ref: 71000858
name: Watkins-Coleman House
state: utah
county: wasatch
city: Midway
address: 5 E. Main St.
gers_id: 7e89a8c2-11a0-4793-bad6-61bc4fb10ff4
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.471851
lat: 40.512614925
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000858.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000858.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000858
anchor:
  lon: -111.471851
  lat: 40.512614925
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c361e6c31de5bc0d285fd439f41444003c3031434de5bc0a32f73709f4144409294f43034de5bc0fe2ac0779b414440db070f8931de5bc099c1734a9b4144404c361e6c31de5bc0d285fd439f414440
  bbox:
  - -111.4719355
  - 40.5125516
  - -111.4717665
  - 40.5126782
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 40626d05-e884-42ed-918c-f2e8b0f1f942
  judge_agent: c23d2adf-92e7-4567-a5da-f6f0908af743
  fix_agent: 01048e14-83c3-4b50-a308-2d0134e00b5a
  rejudge_agent: f8166957-c335-4805-9119-f15180410ae1
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000858 — Watkins-Coleman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF p.1 viewed (see Evidence). No Mapillary used;
NPS nomination evidence was sufficient.

## Evidence

1863 Watkins-Coleman House: two stories, partial basement, about 46x47 ft, pot-rock foundation, hand-pressed brick painted red, white sandstone quoins/trim, gables and lean-tos, wood shingles stained green, lacy wood bargeboards on cornice/eaves, east porch enclosed into kitchen, north bathroom addition. Photos p.1 viewed (front, steep cross gables, ivy). Section 7 read.

## Match decision

Named top candidate 'Watkins-Coleman House', score 53.2, margin 52.8, 184 m2; name + size convergence. Confident.
Anchor = footprint ring vertex-mean (-111.471851, 40.512614925),
never the NRHP point [-111.47185683799995, 40.51244768300006]. Footprint 184.2 m2,
dist 11.8 m, score 53.2, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Watkins-Coleman House'. Duplicate-GERS check within tranche UT-9: chosen GERS
used by this model only (see tranche-ut9.json).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.0 m, total 9.0 m. Eave 6.0/ridge 9.0 m two-story steep-gable proportion; Overture height 4.40 m ML rejected as roof mean.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Lacy bargeboard silhouette + finials/pendants on front gable, west lean-to volume, enlarged front porch with rail/spindle band, pedimented window heads; front openings regularised. FOOTPRINTS unchanged; candidate regenerated and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 71000858 (wasatch)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py and compared with nomination photos/Section 7 evidence in cache-ut9 and building README. Wall texture is not shown by that renderer (cream default), so materials were also checked against the candidate's wall texture/palette.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 3/5
- Features: 3/5
- Materials/color: 4/5
- Footprint fit: 4/5

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Green cross-gabled roof, red brick and quoins read, but lacy bargeboards/finials, lean-tos and steep front-gable bay rhythm are weak and porch is undersized.
footprintProblem: none

Fix instructions: Add bargeboard/finial silhouette, lean-to volumes, enlarge porch and regularise front openings.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf rendered with pipeline/render_gltf_png.py (wall texture not shown; sculpt.py palette/texture checked) and compared with cache-ut9 nomination photos/Section 7 and README evidence. Scores are massing/openings/features/materials/footprint-fit.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Green cross-gabled roof dominates; lacy bargeboards/finials, lean-tos, quoins and porch are weak vs steep-gabled photo front.
footprintProblem: none
Regression check: Windows regular; bargeboard dots risk over-complication; no floating features; silhouette roof-heavy.
Justification: Red brick/green shingle/white trim palette strong and footprint confident, but mean below 3.5.
