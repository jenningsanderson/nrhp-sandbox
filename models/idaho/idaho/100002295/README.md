---
nrhp_ref: '100002295'
name: Gardiner Peak Lookout
state: idaho
county: idaho
city: Darby (MT)
address: Gardiner Peak, West Fork District, Bitterroot NF
gers_id: bdf68ad5-4382-427a-b186-873abbd9943e
overture_version: 1
status: finished
held_reason: null
lon: -114.7665444
lat: 45.969951325
eave_height_m: 5.9
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002295.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002295.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002295
sculpt: sculpt.py
anchor:
  lon: -114.7665444
  lat: 45.969951325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000052126d220eb15cc0e6a617c627fc464099a48d7e0fb15cc0ebbf739428fc4640f8640ffe0fb15cc08d8f60f426fc4640b1d2eea10eb15cc01c36db2626fc464052126d220eb15cc0e6a617c627fc4640
  bbox:
  - -114.7666011
  - 45.9699143
  - -114.7664877
  - 45.9699884
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002295 — Gardiner Peak Lookout

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate). No stage-4.
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1936-pattern L-4 lookout: 14x14ft wood-frame cab pyramidal cedar-shingle roof atop 10ft timber tower, four cross-braced legs on concrete footings, single-flight stair north corner to catwalk trap, catwalk two-rail with diagonal corner bracing, drop siding lower cab, stove pipe SE slope, entry east edge of SW wall (3-light door), four 3-light windows west of entry, other three walls five 3-light windows each, centre casement. Photos in Text PDF (interior/exterior). Outhouse 150ft east not modelled.

## Match decision

score 79.2, name-sim 1.00, dist 0.8m; 41.6m2 outline = tower/catwalk extent, cab inset documented 4.27m square.
Candidate bdf68ad5-4382-427a-b186-873abbd9943e v1 score 79.2, dist 0.8m, area 41.6m2, height None, evidence ['dist 0.8m', "name-sim 1.00 'Gardiner Peak Lookout'", 'house-number in building name']; score>=34.
Anchor = footprint ring vertex-mean (-114.7665444, 45.969951325), never the NRHP point [-114.76660599999997, 45.96995000000004].
Duplicate GERS: none in this tranche for this footprint.
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at -22.9deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch openings at documented counts, bay rhythm
   per Section 7/photos; no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps as
   documented; lettering not modelled.

Heights eave 5.9 m / total 7.6 m from nomination stories/dimensions and photo proportion.
Wall [0.76, 0.7, 0.58, 1], roof [0.44, 0.36, 0.28, 1], accent dark glass, texture clapboard — documented material colours; wall baseColorFactor over light pattern texture.
Gaps: Telecom shed between legs (noncontributing) omitted; solar panels/antennae omitted. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31)

White cab with drop-siding lower band and shallow light cedar-shingle pyramidal roof with wide eaves, apex block removed; dark timber legs with cross-bracing on concrete footings; stair stringers to the catwalk trap; two-rail catwalk with diagonal corner bracing; three-light sash pattern on five windows per wall and four plus entry on the SW wall.

footprintProblem: none
Status remains HELD pending independent re-judge; stage-3 judge scores in JUDGE.md are unchanged. `rounds/stage-5.gltf` is byte-identical to the no-argument `candidate.gltf`.

## Stage-6 fix (2026-12-31)

Stage-6 fix: windows five clear sash per wall (four + entry SW) with two horizontal bars = three lights, no vertical barcode stripes; white cab texture with white baseColorFactor (no double-darkening); accent stays dark timber for legs/stove pipe; catwalk rails sparse two-rail.

footprintProblem: none
Status remains HELD (capped ship) pending independent re-judge; JUDGE.md unchanged. `rounds/stage-6.gltf` is byte-identical to the no-argument `candidate.gltf`; rendered 4 azimuths z-buffered with texture x factor and regression-checked vs stage-5.

## Judge reviews

# 100002295 — Gardiner Peak Lookout — independent judge, stage 3

Independent judge (did not sculpt this model). Rendered rounds/stage-3.gltf at four rotations (az45/135/225/315) and compared against nomination Section 7 text and NPS photos in the tranche cache. No sculpt.py/README edits.

Scores: 3.5/3.0/3.0/2.5/4.0 = 3.2
Verdict: HELD
Largest discrepancy: Tower has no cross-bracing and cab/roof are tan-brown instead of white cab with light cedar-shingle pyramid roof.
footprintProblem: none

Rubric order: massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar mean >= 3.5, no category < 3, footprint fit >= 3; footprint fit capped below 3 for too-big/too-small/unsure-match.

## Assessment

14x14 ft cab on 10 ft tower, catwalk, five windows per wall, four plus entry on the SW wall, stove pipe and catwalk-extent footprint are correct in count. Photos show a white cab, shallow light-shingle pyramidal roof with wide eaves and dark timber X-braced legs; model roof is steep brown, walls tan, legs pale with only horizontal girts, stair treads float without stringers, railing is one rail without diagonal corner bracing, three-light sash render as two-row grids, and a cream block caps the apex. Drop-siding lower cab is only a thin band.

## Fix instructions (next round)

- White cab/drop siding, light cedar pyramid roof at photo pitch/eaves; remove apex block.
- Dark timber legs with X cross-bracing on concrete footings; stair stringers to catwalk trap.
- Two-rail catwalk with diagonal corner bracing; three-light sash pattern.

Final scores: 3.5/2.5/3.5/3.5/4 = 3.4
Verdict: HELD
Largest discrepancy: Three-light windows regressed to dense vertical barcode stripes instead of five clear sash per wall with horizontal lights.
footprintProblem: none
Final scores: 3.5/3.5/3.5/3.5/4 = 3.6
Verdict: PASS
Largest discrepancy: Cab window band reads as near-solid black glass with white framing too weak, and the tan pyramid roof is steeper/more saturated than the light cedar roof in photos.
footprintProblem: none
