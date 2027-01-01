---
nrhp_ref: 82004107
name: Tanner, A. N., House
state: utah
county: box_elder
city: Grouse Creek
address: Grouse Creek
gers_id: 6468d2ec-8646-4333-9dc0-8896ae9f5ff0
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -113.89176442499999
lat: 41.7026276
eave_height_m: 6.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004107.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004107.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004107
anchor:
  lon: -113.89176442499999
  lat: 41.7026276
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002c9a739513795cc0c11fd9b7eed94440263cfc9012795cc080780206eed944402c4487c011795cc097242aaff0d94440fc016ac512795cc0d8cb0061f1d944402c9a739513795cc0c11fd9b7eed94440
  bbox:
  - -113.8918203
  - 41.7025764
  - -113.8917085
  - 41.7026788
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004107 — Tanner, A. N., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

A. N. Tanner House, Grouse Creek: two-story brick rectangular main block, gable roof, symmetrical three-over-three facade with centered gabled pavilion, gable-end brick chimneys, stone foundation, molded cornice, segmental corbelled brick openings; 1.5-story brick rear extension, hipped roof, centered rear gable dormer. Stone granary on site not modelled. Photo p.1 viewed (NW facade).

## Match decision

Top candidate 18.7 m, score 21.3, 56 m2 9.4x11.4 m bbox SW of point; <=25 m rule, size converges with compact two-story house+rear extension, margin 7.4; identity held (low score, remote point).
Anchor = footprint ring vertex-mean (-113.89176442499999, 41.7026276),
never the NRHP point [-113.89154101899999, 41.702678038000045]. Footprint 56.0 m2,
dist 18.7 m, score 21.3, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.4 m, total 8.8 m. Eave 6.4/ridge 8.8 m from photo proportion (two stories); Overture height 1.43 m ML rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Centered gabled pavilion projected north with arched upper window; strict three-over-three facade retained with segmental corbelled heads over the flanking windows; molded cornice band strengthened; gable-end chimneys enlarged. Remote-match identity/size remains held, not re-verified.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 82004107

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.70)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Compact two-story block + rear extension read, but symmetrical three-over-three facade, centered gabled pavilion and segmental corbelled openings do not; 56 m2 footprint at 18.7 m, score 21.3, identity weak.

Fixes (next round, stage 5+): Centered pavilion, strict 3-over-3 rhythm, gable-end chimneys, molded cornice; verify remote match identity/size before detailing.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: Centered pavilion/3-over-3 facade present (rot2) but weak; 56 m2 footprint at 18.7 m, score 21.3, identity unproven.
footprintProblem: unsure-match

Justification: Cornice/chimneys/segmental heads improved; no regression. Identity-held.
