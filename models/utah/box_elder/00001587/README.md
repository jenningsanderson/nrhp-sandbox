---
nrhp_ref: 00001587
name: Glover, William and Nettie, House
state: utah
county: box_elder
city: Brigham
address: 106 West 100 North
gers_id: a97504fa-0489-4b83-ac4c-33db46de2653
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.017636075
lat: 41.51311135
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001587
anchor:
  lon: -112.017636075
  lat: 41.51311135
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000000a2050d22015cc09099b0a2abc144401932c3eb1f015cc07324e18cabc14440855be3d81f015cc047db42a1afc14440362b91fa21015cc0655012b7afc1444000a2050d22015cc09099b0a2abc14440
  bbox:
  - -112.0177033
  - 41.5130478
  - -112.0175688
  - 41.5131749
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 00001587 — Glover, William and Nettie, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1904 one-and-one-half-story brick Victorian Eclectic central-block-with-projecting-bays house on coursed-ashlar stone foundation; central block hipped roof with crest/hip-knobs, two corbelled brick chimneys, gabled bays projecting south (front, shingled gable, arched window) and east, south porch under bellcast extension of main roof, 1/1 double-hung and fixed-pane windows. Photos p.1 viewed.

## Match decision

Point-in-footprint, score 90, 149 m2, margin 62.5; top candidate accepted.
Anchor = footprint ring vertex-mean (-112.017636075, 41.51311135),
never the NRHP point [-112.01769291899996, 41.51317047600003]. Footprint 149.3 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.6 m. Eave 4.6/ridge 7.6 m from photo proportion (1.5 stories, steep hip); Overture height 3.95 m ML rejected as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Shortened hip ridge (7.6→7.0 m); south+east gabled bays projected clear of the central block with fixed-pane pairs; bellcast porch roof extension on enlarged columns; crest/hip knobs and both corbelled chimneys enlarged; shingle courses on south gable; regular 1/1 rhythm completed on west elevation.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 00001587

Independent judge (did not sculpt this model; UT-10 Box Elder tranche).
Candidate rendered with `pipeline/render_gltf_png.py` from `candidate.gltf`
(single isometric view; wall texture not shown by renderer, materials judged
from sculpt texture/colour + render) and compared against nomination
Photos p.1 + Section 7 text in cache-ut10 and the building README evidence/
match decision. Regression/detail pass: window regularity, bay rhythm and
silhouette details (spires/towers/signs/porches/chimneys/dormers) checked
against NPS text/photos; complexity without evidence counted as defect.

Final scores: massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.0, footprint fit 4.0 (mean 3.00)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean ≥3.5, no category <3, footprint fit ≥3; ship everything with quality noted either way)

footprintProblem: none

Largest discrepancy: Steep hipped roof dominates and lengthens the house; south gabled bay, bellcast porch extension and crest/hip-knobs barely read, openings sparse on visible elevations.

Fixes (next round, stage 5+): Shorten/raise hip to photo proportion; project south+east gabled bays clearly; bellcast porch roof; both corbelled chimneys and crest knobs; regular 1/1 + fixed-pane rhythm.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Steep hip roof still dominates/lengthens house; south/east gabled bays and bellcast porch read only weakly, openings sparse.
footprintProblem: none

Justification: Chimneys/crest knobs and 1/1 rhythm improved vs stage 3; no over-complication. Below pass bar on massing/openings/features.
