---
nrhp_ref: 00001583
name: Knudson, Jonathan and Jennie, House
state: utah
county: box_elder
city: Brigham City
address: 48 South 100 East
gers_id: 4c43d20b-1e3d-4412-9422-60a735584acf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.0145437125
lat: 41.5090046125
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001583.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001583.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001583
anchor:
  lon: -112.0145437125
  lat: 41.5090046125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000094268f3ee005cc0e137cf2225c14440c8e5e4eaec005cc04040081225c144407bec78ddec005cc0b031f9b028c144403fba2242ed005cc0033054b428c14440755ab741ed005cc086e05dd328c14440fc790904f0005cc0cdd4daea28c14440b5b39e10f0005cc0dbbc169925c14440dfc2baf1ee005cc07681dc8f25c14440094268f3ee005cc0e137cf2225c14440
  bbox:
  - -112.0146524
  - 41.5089438
  - -112.0144571
  - 41.5090612
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001583 — Knudson, Jonathan and Jennie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1898-1901 two-and-one-half-story Victorian Eclectic central-block-with-projecting-bays house on raised metamorphic stone rubble foundation; primary facade east with large gable end of projecting bay (right/south), engaged round turret with conical roof, dentilled cornice and garland frieze (left/north), pedimented wrap-around porch centre wrapping to south facade on eight Tuscan columns; shingled gable ends, tripartite attic window, square fixed-pane + coupled 1/1 windows. Photos p.1 viewed.

## Match decision

Top candidate 7.7 m, score 32.3 (<34), 194 m2, margin 13.1 over next; <=25 m rule with size convergence for 2.5-story house+porch/turret; identity held (score below bar).
Anchor = footprint ring vertex-mean (-112.0145437125, 41.5090046125),
never the NRHP point [-112.01451013599996, 41.50887518300004]. Footprint 193.7 m2,
dist 7.7 m, score 32.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 10.6 m. Eave 7.0/ridge 10.2, turret cone 10.6 m from photo proportion (2.5 stories on raised foundation); Overture height 5.44 m is ML eave-ish, not total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Lowered main/bay ridges toward photo proportions; continuous joined east+south porch roof on eight enlarged Tuscan columns; dentilled cornice/garland frieze band with brackets; tripartite attic side lights; distinct turret cornice ring, cone and finial; shingle courses on projecting gable. Identity still held (score 32.3) — not re-verified in this round.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 00001583

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5 (mean 2.90)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Turret, projecting gable bay and wrap porch are present, but the dark roof mass swallows the east facade and the porch roof reads fragmented; dentilled cornice/garland frieze and tripartite attic window do not read.

Fixes (next round, stage 5+): Rebalance roof planes toward photo proportions; make turret cone + shingled gable ends distinct; continuous pedimented porch roof on eight Tuscan columns; add frieze/attic-window detail. Verify identity (score 32.3) before further sculpting.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: Roof mass still swallows east facade; porch/turret now read in SE/rot3 but dentilled frieze/tripartite attic window remain faint, and identity (score 32.3) is unproven in cache.
footprintProblem: unsure-match

Justification: Turret cone, projecting gable bay and continuous wrap porch verified from multiple angles; no regression beyond panelization seams. Identity-held: cache text/photos do not prove footprint identity.
