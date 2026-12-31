---
nrhp_ref: 08000060
name: Muir House
state: utah
county: cache
city: Mendon
address: 145 S. Main St.
gers_id: 0fc75852-4ca7-47e4-acbf-123039ce3da2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.9770451
lat: 41.70512143333333
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000060.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000060.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000060
anchor:
  lon: -111.9770451
  lat: 41.70512143333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bbc7e3b386fe5bc09ea4afd63fda4440eb4b80ab86fe5bc0fc44549742da444061342bdb87fe5bc03701e19e42da44402073afdd87fe5bc0e4ee18c341da4440906d742989fe5bc0b56a7ccb41da4440a2aa532f89fe5bc0d35b4de83fda4440bbc7e3b386fe5bc09ea4afd63fda4440
  bbox:
  - -111.9771231
  - 41.7050732
  - -111.9769696
  - 41.7051581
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000060 — Muir House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

1869 one-story quartzitic stone hall-parlor house south, symmetrical central entrance inset deep thick wall flanked two windows, random rubble ashlar quoins alternating colours stone lintels/sills, c.1885 frame cross-wing north drop-novelty siding dark brown olive woodwork 2/2 windows, c.1935 rear frame addition shed roof, cedar shingle roofs, chimney removed. Photos PDF undigitized; text only.

## Match decision

Reassigned to candidate 2 (score 11.6, dist 28.4 m from NRHP point): address geocode inside its bbox, L-shaped 98 m2 trace matches stone house+crosswing; top candidate 308 m2 merged trace west rejected, candidate 1 south rejected. Identity held.
Anchor = footprint ring vertex-mean (-111.9770451, 41.70512143333333),
never the NRHP point [-111.97720046899997, 41.704830462000075]. Footprint 97.8 m2,
dist 28.4 m, score 11.6, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.6 m, total 5.8 m. 1-story stone; eave 3.6/ridge 5.8 inferred; Overture h 3.93 (candidate 0). Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Symmetrical stone facade with deep inset arched central entrance flanked by enlarged windows, ashlar trim quoins and water table, dark frame cross-wing 2/2 windows, rear shed addition kept.

Could not fix: Identity held (reassigned) and Photos undigitized; proportions/openings unverifiable.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [13.9, 5.8, 9.4] m, ymax 5.8 m,
726 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 08000060 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; identity-held, form unverifiable — HELD. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held (reassigned, 28.4 m) and undigitized: stone hall-parlor south portion and dark frame cross-wing proportions/openings unverifiable, inset central entrance not readable.
footprintProblem: unsure-match
Fix instructions: Confirm identity and obtain photos; then symmetrical stone facade with deep inset door flanked by two windows, ashlar quoins, frame cross-wing 2/2 windows, rear shed addition.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 170 -> stage2 326 -> stage3 414 (monotonic detail add, no stage-4 geometry change by judge). Bbox [13.9, 5.8, 9.4] m (x/y/z), ymax 5.8 m. Palette wall/roof/trim/accent = [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held (reassigned) and Photos PDF undigitized; stone/frame proportions are unverifiable.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 414 -> stage5 726; bbox [13.9, 5.8, 9.4] m (x/y/z), ymax 5.8 m; palette [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Deep inset central entrance, quoins/water table, dark cross-wing and rear shed follow Section 7, but identity/undigitized stays HELD.
