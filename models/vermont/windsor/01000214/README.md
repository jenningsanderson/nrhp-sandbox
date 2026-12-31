---
nrhp_ref: '01000214'
name: St. Pauls's Episcopal Church
state: vermont
county: Windsor
city: Royalton
address: Jct. of Bridge St. and VT 14
gers_id: 0b189eac-e409-4545-b5d0-6bc6c9eed921
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
  tower entrance with bracketed hood, brackets under flat tower roof, single large Gothic chancel window,
  taller side windows, whiter walls. Still held: tower is squat/short vs photos, side stained glass reads
  as plain rectangular 4-pane units, roof is dark grey rather than light standing-seam metal, and the
  assumptive footprint excludes the projecting tower.'
lon: -72.54629912499999
lat: 43.8154574
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000214
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix verified:
    tower entrance with bracketed hood, brackets under flat tower roof, single large Gothic chancel window,
    taller side windows, whiter walls. Still held: tower is squat/short vs photos, side stained glass
    reads as plain rectangular 4-pane units, roof is dark grey rather than light standing-seam metal,
    and the assumptive footprint excludes the projecting tower.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2.5
footprint_problem: assumptive match (score 31.3); footprint excludes projecting tower, added per Section
  7 and flagged
sculpt: sculpt.py
anchor:
  lon: -72.54629912499999
  lat: 43.8154574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dba4a2b1f62252c0263b91bb63e84540c8618b38f82252c02da2dc6c62e84540b7e5c86ff62252c0d60c5f155ee8454000c974e8f42252c0cfa513645fe84540dba4a2b1f62252c0263b91bb63e84540
  bbox:
  - -72.5464002
  - 43.8153712
  - -72.546198
  - 43.8155436
publishable: false
---

# 01000214 — St. Pauls's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1836 vernacular Gothic Revival church, rectangular front-gable 1.5-story, 3x3 bays, white clapboard, standing-seam metal roof, fieldstone foundation (Section 7).
- Projecting 3-story central bell tower, flat bracketed roof, trinity window, louvered Gothic arches at bell chamber, entrance in tower.
- Tall 4x8ft windows, stained glass sides/front, large 6x12ft chancel window rear; brick chimney near south ridge end. Photos viewed.

## Match decision

weak-assumptive defensible: nearest footprint 8.7m, 17.2x8.6m rectangle matching 3x3-bay church; tower modelled projecting from footprint front. Chosen 0b189eac-e409-4545-b5d0-6bc6c9eed921 score 31.3, dist 8.7m,
area 149.3m2, Overture height 7.055206298828125, name None,
evidence ['dist 8.7m']. Anchor = footprint ring vertex-mean
(-72.54629912499999, 43.8154574), never the NRHP point [-72.54610004099999, 43.81537830500008].
Footprint problem: assumptive match (score 31.3); footprint excludes projecting tower, added per Section 7 and flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.4m, tower 9.0m from 1.5 stories + 3-story tower; Overture height 7.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.70/5** (massing_roof 3, openings_bays 2.5, features 2.5, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Tower front has trinity/belfry arches but no entrance door (Sec.7/photos: door in tower) and no bracketed flat-roof/door-hood detail; rear 6x12ft chancel window becomes three ordinary sash, side stained-glass windows are dark 4-pane units, walls render beige not white clapboard. Nave/tower massing otherwise reads.

Stage-5 changes, addressing that discrepancy first: tower entrance door with bracketed hood, brackets under the flat tower roof, single large Gothic chancel window at rear, tall Gothic stained-glass side windows, whiter clapboard. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
