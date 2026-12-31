---
nrhp_ref: 525279
name: Forsgren, Peter and Anna Christena, House
state: utah
county: box_elder
city: Brigham City
address: 59 S 100 E
gers_id: 92e492ca-2944-45ee-81ba-62309d34e659
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.01388554444445
lat: 41.50909479444445
eave_height_m: 4.3
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001737
anchor:
  lon: -112.01388554444445
  lat: 41.50909479444445
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000df8b2fdae3005cc0265c23dd2ac14440deb6a5c4e4005cc0a9de1ad82ac14440c158dfc0e4005cc0f7ddbe5829c14440d8dfc8f2e4005cc0cd5e115729c144401aa144f0e4005cc0fdce407628c14440207821c2e4005cc0928e177728c14440cc79c6bee4005cc08dbd721827c1444003c46ee9e2005cc087b8832227c1444056c2c9ece2005cc0c212b46e28c14440eb257ca5e2005cc0eb91617028c144409e4319aae2005cc08bdf14562ac1444098101890e2005cc0209feb562ac14440564f9c92e2005cc0fc66ac472bc14440511c9b78e2005cc0fc66ac472bc144407a9b487ae2005cc0d8005b142cc1444021af0793e2005cc0434184132cc14440eb0e7393e2005cc0906802452cc14440fde9f5dde3005cc0e96b4c3e2cc14440df8b2fdae3005cc0265c23dd2ac14440
  bbox:
  - -112.0139739
  - 41.5090056
  - -112.0138227
  - 41.5091635
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001737 — Forsgren, Peter and Anna Christena, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1857 one-and-one-half-story stucco vernacular Gothic Revival central-passage dwelling; bilaterally symmetrical west primary facade with steeply pitched central cross gable, decorative bargeboard on cross gable and gable ends, upper door in cross gable above main doorway with pedimented pilaster surround, pediment-trimmed 2/2 sash windows; rear ell + later frame additions east. Photos p.1 viewed.

## Match decision

Top candidate 4.4 m, score 35.6, 165 m2; second (66 m2, 5.7 m) rejected by size as outbuilding/addition fragment, house footprint converges with main block+rear ell. Accepted, margin small but size-decisive.
Anchor = footprint ring vertex-mean (-112.01388554444445, 41.50909479444445),
never the NRHP point [-112.01379408099996, 41.50906164300005]. Footprint 164.8 m2,
dist 4.4 m, score 35.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.3 m, total 7.6 m. Eave 4.3/ridge 7.6 m from photo proportion (steep Gothic gables, 1.5 stories); Overture height 3.82 m ML below ridge.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Narrowed/steepened central cross gable; upper door with pilaster-and-pediment surround; bargeboard brackets; pediment-trimmed symmetrical 2/2 sash on the west facade.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 02001737

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 3.5 (mean 2.90)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Central cross gable present but roof planes swallow symmetrical west facade; upper door in cross gable, pedimented surround and decorative bargeboard missing/weak.

Fixes (next round, stage 5+): Narrow/steepen cross gable; upper door + pedimented pilaster surround; bargeboard; symmetrical pediment-trimmed 2/2 sash.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Roof planes still swallow symmetrical west facade; upper door/bargeboard present (rot1) but faint.
footprintProblem: none

Justification: Cross gable steepened, pedimented sash regularised; no regression. Below bar.
