---
nrhp_ref: 91001543
name: Hotel Brigham
state: utah
county: box_elder
city: Brigham City
address: 13 and 17 W. Forest St.
gers_id: aa797a0c-2fa1-48ce-b32c-6d04616fae45
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0162516
lat: 41.51012029230769
eave_height_m: 11.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001543.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001543.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001543
anchor:
  lon: -112.0162516
  lat: 41.51012029230769
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e000000e3f2695f0a015cc092ff6e264bc1444068fdd24705015cc0b64b1b0e4bc14440ec51b81e05015cc033c923134bc144405792e11d05015cc090d959f44ec144407193ac1e0b015cc031d120054fc14440e1fd028b0d015cc06688be164fc1444029db76900d015cc0c7ca79104cc14440f4f862940c015cc0320ba30f4cc1444088b839950c015cc0b1c22d1f49c14440dcb694980c015cc0b76bf8cc48c14440a79201a00a015cc028df22e648c14440841843940a015cc0b61d09ea4ac14440d7d182610a015cc051e2cee04ac14440e3f2695f0a015cc092ff6e264bc14440
  bbox:
  - -112.0164529
  - 41.5100342
  - -112.0159373
  - 41.5102261
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: c2127479-871a-4cf6-a779-3800a0c90367
  judge_agent: 07672e8b-f5a2-46de-a045-5858247f6095
  fix_agent: 812e4720-8b7a-4457-b182-685d12522b39
  rejudge_agent: fcdc8a47-9df9-4a0f-abb3-8f1c0b874abc
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001543 — Hotel Brigham

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Hotel Brigham 1914/1924: rectangular three-story brick commercial/hotel building, north facade to Forest St, wide overhanging eave, pairs of medium sash windows evenly spaced on two upper floors, ground-floor storefronts, two phases spliced with continuous second-story facade, twelve-foot alley separation at ground level between phases (not modelled as void). Photo p.1 viewed (N facade).

## Match decision

Point-in-footprint, score 90, 627 m2, margin 62.2; accepted (trace includes both phases).
Anchor = footprint ring vertex-mean (-112.0162516, 41.51012029230769),
never the NRHP point [-112.01596898599996, 41.51021337000003]. Footprint 626.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name Certified DEF LLC. Duplicate-GERS check within tranche UT-10: chosen GERS
used by this model only (asserted in generator).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.2 m. Eave 11.4, total 12.2 m from photo (three stories, overhanging eave); no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS text/photos sufficient).

## Stage 5 fix

Wide overhanging eave enlarged with north brackets; regular paired sash on both upper floors and storefront row enlarged/regularised on the north facade; two-phase splice pier and ground-level alley separation shadow gap added.
Panelized large wall/roof planes (identical geometry, subdivided) so openings, bays and silhouette features read in renders and are not swallowed by single-triangle sorting. FOOTPRINTS/anchor unchanged; `candidate.gltf` rebuilt and copied to `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 91001543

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

Largest discrepancy: Long three-story block reads, but wide overhanging eave, evenly spaced paired upper sash and ground storefronts are sparse/unreadable on visible elevations; two-phase splice absent.

Fixes (next round, stage 5+): Strong overhanging eave; regular paired sash both upper floors; storefront row; subtle phase splice/alley separation at ground level.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Candidate (= rounds/stage-5.gltf, hash-verified) rendered SE via pipeline/render_gltf_png.py projection and inspected from four azimuths so west/north primary facades hidden in default SE view were scored on geometry, compared vs cache-ut10 nomination Photos p.1/Section 7 and README evidence. Regression check included window/bay regularity and silhouette over-complication.

Re-judge scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: North paired sash/storefronts read (rot2, hidden in SE) but wide overhanging eave/brackets weak; roof slab dominates.
footprintProblem: none

Justification: Phase splice/alley gap added; no regression. Below bar.
