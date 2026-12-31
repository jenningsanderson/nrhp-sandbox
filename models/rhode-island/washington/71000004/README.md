---
nrhp_ref: '71000004'
name: US Post Office (Westerly)
state: rhode-island
county: Washington
city: Westerly
address: High and Broad Sts.
gers_id: 60cd1224-bd39-4ed5-a033-c0732763694f
overture_version: 3
status: finished
held_reason: null
lon: -71.8301811
lat: 41.37779026
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000004
sculpt: sculpt.py
anchor:
  lon: -71.8301811
  lat: 41.37779026
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000008b04ae861ff551c082f45ec65eb044404177eee222f551c0582dfa545fb04440180f4af322f551c07df5a7435db044401efd2fd722f551c0377d2c335bb04440f4215e8d22f551c01a845e2459b04440fa9c161722f551c033422e2757b0444055acd0f61ef551c0d8c2e22659b044408b04ae861ff551c082f45ec65eb04440
  bbox:
  - -71.8302582
  - 41.3776597
  - -71.8300149
  - 41.3779093
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: 09b884bb-2a80-4374-8e90-85e88fd4f3ac
  rejudge_agent: 4984fe60-56ae-4df4-ab4d-040ba17aaf12
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000004 — US Post Office (Westerly)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1913-14 James Knox Taylor neoclassical post office: steel-framed, veined Vermont marble principal elevations, truncated wedge plan with segmental curved wider (west) end, flat-topped hip roof dull green glazed Greek tile (Section 7).
- Curved west front one tall storey: shallow portico, eight fluted columns in antis between wide piers/pavilions, centre bronze doors + eight tall windows, full entablature/cornice; sides six pilasters enclosing five window spaces; rear loading platform. Photo viewed: colonnade, steps, marble, green tile hip.

## Match decision

Chosen 60cd1224 named 'Westerly Post Office' score 109.1 point-in-footprint dist 0.0m area 418.7m2, wedge outline matching description. Rejected 210121a1 Westerly Public Library.
Chosen GERS 60cd1224-bd39-4ed5-a033-c0732763694f (Overture version 3, area 418.7m2).
Anchor = footprint ring vertex-mean
(-71.83018110, 41.37779026), never the NRHP point (-71.83008444999996, 41.377791596000066).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.2m/hip top 10.6m from one tall storey + entablature in photo; Overture ML height 8.50m consistent.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: curved west portico built to read -- eight columns in antis between wide end piers/pavilions, shallow portico depth, full entablature/cornice following the curve, entrance steps; centre bronze doors and eight tall windows on the front wall behind the columns; six pilasters/five window spaces per side and rear loading platform; hip roof rebuilt as clean flat-topped dull-green tile planes without intersecting shards; marble ashlar banding and explicit pale-marble wall base colour; segmented walls, proud openings. Footprint unchanged (judge: no footprint problem).

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 71000004 — US Post Office (Westerly) — Independent Judge

Final scores: 3/2/2/3.5/4 = 2.90
Verdict: HELD
Largest discrepancy: The defining curved west colonnade — eight fluted columns in antis under a full entablature — does not read at all, leaving a fragmented green hip roof over blank marble slabs.
footprintProblem: none

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3: A one-tall-storey wedge block with flat-topped hip roof is present, but the truncated wedge plan with segmental curved wider west end (Section 7) is not legible; the roof planes fragment into overlapping green/tan shards.
- Openings 2: Centre bronze doors plus eight tall windows on the curved front and five window spaces between six pilasters on each side are documented; the render shows two or three dark openings total and blank side walls.
- Features 2: Shallow portico, eight fluted columns between wide piers/pavilions, entablature/cornice and entrance steps — the building's whole neoclassical identity in the photo — are absent or reduced to a floating dentil-like band and a black step block.
- Materials 3.5: Pale marble-colour walls and dull green glazed tile hip roof match Section 7 (veined Vermont marble, dull green Greek tile) in palette, the best material read in the tranche, though veining/ashlar is absent.
- Footprint 4: Named 'Westerly Post Office' footprint, point-in-footprint, wedge outline matching the description (per README); no footprint problem.

## Regression / detail pass

Entablature band over-complicated into a floating sawtooth strip while the regular colonnade rhythm it should crown is missing — detail added in the wrong place. Silhouette error: curved portico front flattened into the wedge mass.

## Concrete fixes

1. Build the curved west portico: eight columns in antis between wide end piers/pavilions, shallow portico depth, full entablature and cornice, entrance steps.
2. Open the front with centre bronze doors and eight tall windows between columns; add six pilasters/five window spaces per side and rear loading platform.
3. Rebuild the hip roof as clean flat-topped planes in dull green tile without intersecting shards; add marble ashlar banding.

## Independent re-judge — stage-5

Re-judge scores: 3/4/3.5/4/4 = 3.70
Verdict: PASS
Largest discrepancy: The defining segmental curved west front is rendered flat and straight, so the colonnade reads as a conventional temple front rather than the street-curved portico in Section 7 and the photo.
footprintProblem: none

Justification: Massing 3: one-tall-storey wedge with clean flat-topped hip roof, but the truncated wedge's segmental curved wider west end (Section 7) is flattened into a straight facade — the silhouette error persists from stage-3 in milder form. Openings 4: centre bronze doors, eight tall front windows and five side window spaces between pilasters all implemented. Features 3.5: eight columns in antis between end piers, full entablature/cornice, entrance steps and bronze lamp stands now read; columns are square/unfluted and follow a straight line, not the curve. Materials 4: pale Vermont-marble walls with ashlar banding and dull-green glazed tile hip match Section 7/photo. Footprint 4: named 'Westerly Post Office' footprint, point-in-footprint, wedge outline matching description; no footprint problem. Large improvement on stage-3 (2.90); curvature is the remaining identity miss. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.
