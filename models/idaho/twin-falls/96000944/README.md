---
nrhp_ref: '96000944'
name: Twin Falls Canal Company Building
state: idaho
county: twin-falls
city: Twin Falls
address: 162 2nd St., W
gers_id: 6b09bc99-b936-4701-bd1a-ce1be3e90b65
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4723461
lat: 42.555765825
eave_height_m: 4.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000944.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000944.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000944
sculpt: sculpt.py
anchor:
  lon: -114.4723461
  lat: 42.555765825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006676cc2f399e5cc0156d33ba284745402dc1f39c3e9e5cc0fb157ce420474540ed7b79a63c9e5cc0bb8e82f11d47454025315239379e5cc0402663c6254745406676cc2f399e5cc0156d33ba28474540
  bbox:
  - -114.4725716
  - 42.5556013
  - -114.4721206
  - 42.5559304
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 2.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000944 — Twin Falls Canal Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1909 one-story brick Canal Company building 25x125ft taking whole lot, diagonal NW-corner entrance with sandstone columns/arch/nameplate, brick corbelling, brick piers above cornice, deep-reveal fixed single-pane windows with transoms (some divided/small panes), continuous concrete sill west, windows to sidewalk north, concrete foundation canted water table. Photos NE (long side, garage door) + SE corner entry.

## Match decision

score 90 point-in-footprint but 529.9m2 outline 38x14m vs documented 38.1x7.6m; model inset to documented width on street side, merged rear not modelled.
Candidate 6b09bc99-b936-4701-bd1a-ce1be3e90b65 v2 score 90.0, dist 0.0m, area 529.9m2, height 5.489062786102295, evidence ['point-in-footprint', 'dist 0.0m']; score>=34.
Anchor = footprint ring vertex-mean (-114.4723461, 42.555765825), never the NRHP point [-114.47223023599997, 42.55585660000003].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 44.2deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 4.6 m / total 5.4 m from nomination stories/dimensions and photo proportion.
Wall [0.56, 0.34, 0.26, 1], roof [0.34, 0.31, 0.29, 1], accent dark glass, texture brick — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Nameplate lettering not modelled; merged outline width flagged too-big. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Diagonal corner entrance attached to the building corner as a diagonal wall face with sandstone columns, arch and nameplate panel, steps; floating panel geometry deleted; brick corbelling/dentils, deep window reveals with pilasters between, continuous west concrete sill, north windows extending to the sidewalk and photographed garage door on the long side; piers above cornice with coping; flat roof inset inside parapet. Merged rear outline remains footprintProblem too-big; model inset to documented 25x125 ft.

footprintProblem: too-big
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Judge reviews

# 96000944 — Twin Falls Canal Company Building — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.0/3.0/2.0/3.5/2.5 = 2.8
Verdict: HELD
Largest discrepancy: Diagonal NW-corner entrance is a detached black panel floating away from the building.
footprintProblem: too-big

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

Long one-story brick block at documented 25x125 ft inset, piers above cornice and tall fixed windows with transoms are recognisable, but the signature diagonal entrance with sandstone columns/arch/nameplate is a floating slab separated from the corner in every rotation. Brick corbelling, deep window reveals, continuous west concrete sill, windows-to-sidewalk north and the photographed garage door are missing or replaced by a centre grid door; end walls are blank. Outline merges rear extent beyond documented width (FP capped).

## Fix instructions (next round)

- Attach diagonal corner entry to the NW corner with sandstone columns, arch and nameplate panel.
- Add corbelling, deep reveals, continuous sill and north sidewalk windows/garage door as photographed.
- Delete floating panel geometry; record footprintProblem too-big.

Final scores: 3.5/3.5/2.5/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Diagonal corner entrance with sandstone columns/arch/nameplate is still not legible at the corner; merged rear outline caps footprint fit.
footprintProblem: too-big
