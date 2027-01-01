---
nrhp_ref: 98000641
name: Washakie LDS Ward Chapel
state: utah
county: box_elder
city: Washakie
address: Along Samaria Lake Canal
gers_id: 4057c8eb-afc1-4a22-9336-543c00e989bf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -112.21822588333333
lat: 41.94380411666666
eave_height_m: 4.4
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000641.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000641.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000641
anchor:
  lon: -112.21822588333333
  lat: 41.94380411666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006abe4a3ef60d5cc02bcfcd48cef8444029fdce40f60d5cc02add02aed0f84440815369d5f80d5cc018a023a8d0f84440ce35ccd0f80d5cc0689192c3ccf84440ffa89729f70d5cc0504fc4c7ccf844402828452bf70d5cc06d904946cef844406abe4a3ef60d5cc02bcfcd48cef84440
  bbox:
  - -112.2183126
  - 41.9437489
  - -112.2181545
  - 41.9438684
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98000641 — Washakie LDS Ward Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1939 Washakie LDS Ward Chapel: one-story brick Colonial Revival church, concrete foundation, east primary facade gable end with tall narrow round-arched recessed basket-weave brick panel centred under gable, double-door entrance side of gable under lean-to roof extension, multi-pane symmetrical windows, flared corbelled cornice on gable ends, E-W gable over chapel north intersected by cross-gable south over classrooms. Photos pp.1-2 viewed.

## Match decision

Top candidate 21.2 m, score 18.8, 148 m2, margin 18.8; <=25 m rule, only building-sized candidate near point in abandoned townsite, size converges with chapel+classrooms; identity held.
Anchor = footprint ring vertex-mean (-112.21822588333333, 41.94380411666666),
never the NRHP point [-112.21850177199997, 41.94372435400004]. Footprint 147.6 m2,
dist 21.2 m, score 18.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 7.2 m. Eave 4.4/ridge 7.2 m from photo proportion (one-story chapel, steep gable); Overture height 4.59 m near eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Centred tall round-arched recessed panel under the east gable enlarged with basket-weave course bands; side double door under a stronger lean-to roof on posts; flared corbelled cornice with brackets; symmetrical multi-pane windows; roof ridges lowered (7.2→6.8 / 6.5→6.1 m) so the roof no longer oversizes the walls. Identity remains held (21.2 m, score 18.8).
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 98000641

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5 (mean 2.80)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: unsure-match

Largest discrepancy: Cross-gabled chapel massing reads, but east gable-end tall round-arched basket-weave brick panel, lean-to entrance and flared corbelled cornice are weak; roof oversized vs walls.

Fixes (next round, stage 5+): Centred arched recessed panel under east gable; side double-door under lean-to roof; flared corbelled cornice; symmetrical multi-pane windows. Confirm identity (21.2 m, score 18.8).

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3.5/3.5/3.5/3/2.5 = 3.20
Verdict: HELD
Largest discrepancy: East arched basket-weave panel/lean-to/cornice now read but roof still large; identity (21.2 m, score 18.8) unproven.
footprintProblem: unsure-match

Justification: Ridges lowered, symmetrical multi-pane windows verified; no regression. Identity-held.
