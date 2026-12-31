---
nrhp_ref: 85002779
name: Foss, Oscar, Memorial Library
state: new-hampshire
county: belknap
city: Barnstead
address: Main St.
gers_id: b20fbb0e-2722-44d2-a00f-1470f3bde8a6
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held (belknap-2): merged oversize footprint; modelled
  NE block leaves ~40m SW extension unmodelled, rematch (JUDGE)'
lon: -71.2598652
lat: 43.33935708
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002779
sculpt: sculpt.py
anchor:
  lon: -71.2598652
  lat: 43.33935708
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d82ec8f19ed051c0ddb3aed172ab45401fdb8d999fd051c00028356a74ab45405177afa4a6d051c0ceb689496eab4540a0484101a5d051c06a73524e6aab4540036cf6f69dd051c032a4d46f70ab4540d82ec8f19ed051c0ddb3aed172ab4540
  bbox:
  - -71.2601711
  - 43.3391817
  - -71.2596414
  - 43.3394902
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held (belknap-2): merged oversize footprint;
    modelled NE block leaves ~40m SW extension unmodelled, rematch (JUDGE)'
  sculptor_agent: ebad1fea-9c32-445c-a9c0-86fed5a1c00c
  judge_agent: 42f0daec-e2ef-476d-ba57-7640561e482c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002779 — Foss, Oscar, Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: named match but footprint merged/oversize (630m2); model at NE end; awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF photo 1 viewed)

1-story brick library, 3-bay x 2-bay, long NE facade to Main St, high rockfaced granite foundation, shallow recessed central entry with 2 columns in antis + pediment (OSCAR FOSS MEMORIAL frieze), large side windows (single lower sash, 24-triangular-pane upper), hip slate roof with copper ridge/skylights and brick chimney at each end, end facades with paired high windows flanking projecting chimneys, shallow rear projection + small wooden rear entry. Photo 1 (NE front) viewed.

## Match decision

CONFIDENT identity, footprint merged/oversize: score58.1, dist2.2m, name 'Oscar Foss Memorial Library', but 630.6m2 pentagon extends ~40m SW of the 15.7m-wide NE front edge - original block modelled at NE end of outline, SW extension treated as merged later fabric/parking in ML outline; identity_held on footprint extent only.
Chosen GERS `b20fbb0e-2722-44d2-a00f-1470f3bde8a6` v2, score 58.1, dist 2.2 m, area 630.6 m².
Anchor = footprint ring vertex-mean (-71.259865200, 43.339357080), never the NRHP point (-71.26006459799999, 43.339372989000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs/towers per nomination (u at 121°, front at +v).
2. Openings/features: doors/windows/bays per Section 7 and photo 1.
3. Refinement: bands/cornices, chimneys, columns/porch/steps, clocks/spires as documented; lettering not modelled.
5. Fix (stage-5, judge 3.20 HELD): merged 630.6 m2 footprint cannot be rematched in this dir -- nomination-size block kept at NE end, SW extension not modelled, rematch still owed (footprint held). Geometry fix: protruding portico replaced by shallow recessed entry with columns in antis, flush frieze/pediment, recessed double door; triangular-pane upper sash bands, copper ridge/skylights, granite foundation in trim. Regression check: 3-bay front/end chimney rhythm retained.

Heights eave 4.6 m / total 7.2 m from nomination form and photo proportion.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 85002779 Foss, Oscar, Memorial Library
Judge agent: separate judge (42f0daec-e2ef-476d-ba57-7640561e482c)
Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Rematch footprint: 630.6 m2 pentagon extends ~40 m SW of modelled NE library block.
footprintProblem: merged
One-story brick hip library at NE end matches photo form, chimneys and skylights.
Three-bay front and paired end windows plausible; recessed entry becomes protruding pedimented portico.
Columns in antis, granite foundation band and copper skylight boxes present; frieze lettering absent.
Identity confident by name but footprint merged/oversize, footprint fit 2 holds model.

## Re-judge after stage 5
Re-judge scores: 4/4/3/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Rematch merged footprint; modelled NE block leaves ~40 m SW extension unmodelled.
footprintProblem: merged
Recessed entry with columns in antis, flush frieze/pediment, triangular-pane upper sash bands and granite foundation fix the protruding-portico error; 3-bay front and end-chimney rhythm retained. Copper ridge/skylights render pale trim rather than copper, and merged oversize footprint keeps fit at 2. Same mean as prior 3.20; geometry better, footprint unresolved.
