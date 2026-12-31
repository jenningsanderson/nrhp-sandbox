---
nrhp_ref: '66000004'
name: Gilbert Stuart Birthplace
state: rhode-island
county: Washington
city: Saunderstown
address: 815 Gilbert Stuart Rd.
gers_id: fa569306-62cf-46f3-9f4b-71ca304e8318
overture_version: 4
status: finished
held_reason: null
lon: -71.4447319
lat: 41.520181
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000004.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000004.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000004
sculpt: sculpt.py
anchor:
  lon: -71.4447319
  lat: 41.520181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000407e80ff77dc51c09c919ca795c244404c74f11277dc51c07f0e982c93c24440358012fa74dc51c08a6e62ed94c24440298aa1e675dc51c0a7f1666897c24440407e80ff77dc51c09c919ca795c24440
  bbox:
  - -71.4448241
  - 41.5201164
  - -71.4446397
  - 41.5202456
publishable: true
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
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

# 66000004 — Gilbert Stuart Birthplace

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Gambrel-roofed clapboard house built before 1751, painted dark red, built into hill beside waterfall: north entrance at second-storey level, snuff mill + kitchen ground floor with two south entrances, bedrooms above (Section 7).
- South facade photo viewed: 2 storeys, 5 openings across, small 6/6-type sash, central chimney, steep gambrel/shingle roof. Grist mill across stream and caretaker cottage not modelled.

## Match decision

Chosen fa569306 score 58.1 dist 11.9m area 115.7m2 polygon-overlap 1.00, 12.2x9.6m rectangle in frame; rejected 2f804868 (42.4m2 small east) and 6b55d7a6/8395dde2 (east mill/caretaker complex).
Chosen GERS fa569306-62cf-46f3-9f4b-71ca304e8318 (Overture version 4, area 115.7m2).
Anchor = footprint ring vertex-mean
(-71.44473190, 41.52018100), never the NRHP point (-71.44478863289655, 41.520329856178684).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.4m/gambrel top 8.6m from 2 storeys + gambrel in south photo; Overture ML height 3.82m rejected as under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: walls recoloured to documented dark-red painted clapboard (explicit wall base colour, not pale tan) and roof to weathered wood shingle, trim subdued; south facade completed to five ground openings with small 6/6 sash and the two ground-floor entrances; north entrance added at second-storey level with stone hillside step expressing the built-into-hill section; gambrel roof planes thinned and overhang reduced to photo proportions; segmented walls, proud openings. Evidence note: the south photo shows four upper sash, so the upper row stays four rather than five.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 66000004 — Gilbert Stuart Birthplace — Independent Judge

Final scores: 3.5/3/3/2/4 = 3.10
Verdict: HELD
Largest discrepancy: The house is the wrong colour — pale tan instead of the documented dark-red painted clapboard — and its gambrel roof overhangs as a heavy slab over a facade short of the photo's five openings.
footprintProblem: one-of-several

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3.5: Two-storey gambrel-roofed block with central chimney matches Section 7 and the south-facade photo in bulk and roof form, though the roof planes are slab-like with excessive overhang and the built-into-hill section (north entrance at second-storey level, mill/kitchen ground floor) is not expressed.
- Openings 3: Small sash and south entrances are present, but the south facade shows fewer than the photo's five openings across and window proportions are tall/narrow rather than small 6/6-type sash; north second-storey entrance not legible.
- Features 3: Central chimney and gambrel ends are correct features; snuff-mill/kitchen ground-floor south entrances are not distinguished and no foundation/hillside treatment reads.
- Materials 2: Section 7 states clapboard painted dark red with shingle gambrel roof; the model is uniform pale tan walls with a near-black roof, losing the building's documented colour identity.
- Footprint 4: Chosen footprint is a 12.2x9.6 m rectangle matching the house (polygon-overlap 1.00, per README); grist mill and caretaker cottage omitted, hence one-of-several, but the modelled outline itself fits.

## Regression / detail pass

No ornament over-complication; regular five-opening south rhythm rendered incomplete. Silhouette is broadly right (gambrel + central chimney) but roof slab thickness/overhang exaggerates the cap.

## Concrete fixes

1. Recolour walls to dark-red painted clapboard and roof to weathered wood shingle; keep trim subdued as in the photo.
2. Complete the south facade to five openings with small 6/6 sash and the two ground-floor entrances; add the north entrance at second-storey level.
3. Thin the gambrel roof planes and reduce overhang to photo proportions; express the hillside section with a stone foundation step.

## Independent re-judge — stage-5

Re-judge scores: 4/4/3.5/4/4 = 3.90
Verdict: PASS
Largest discrepancy: The gambrel roof remains a heavy slab and the chimney sits off-centre, but colour, openings and form now match the south-facade photo.
footprintProblem: one-of-several

Justification: Massing 4: two-storey gambrel block with legible gambrel end matches Section 7 and the south photo; roof planes are still thick with generous overhang. Openings 4: five ground openings with two entrances and four upper small sash complete the documented south rhythm (upper row correctly four per photo, not five). Features 3.5: central-ish chimney and gambrel ends correct; north second-storey entrance/hillside step not legible from the south render and mill/kitchen entrances are undifferentiated. Materials 4: dark-red painted clapboard and weathered shingle roof now match Section 7 ('today painted dark red'), fixing stage-3's pale tan; white trim bands are slightly emphatic. Footprint 4: 12.2x9.6 m rectangle fits the house (polygon-overlap 1.00); grist mill and caretaker cottage omitted, one-of-several. No regression vs stage-3 (3.10). Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.
