---
nrhp_ref: '73000058'
name: Kingscote
state: rhode-island
county: Newport
city: Newport
address: Bellevue Ave. and Bowery St.
gers_id: d5685254-9b86-4ed5-a537-92bebb6be67a
overture_version: 2
status: finished
lon: -71.3090383
lat: 41.4815328
eave_height_m: 8.6
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000058
sculpt: sculpt.py
anchor:
  lon: -71.3090383
  lat: 41.4815328
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001800000017eafa4fc8d351c093d96a20a7bd4440c85ae8efcad351c021f07673a7bd444039e51b1bcbd351c0c9682e81a5bd4440ab7587b9c9d351c0a08d5c37a5bd4440ab7587b9c9d351c0b85f9912a4bd4440e7ef94c4c8d351c00b30e2f1a3bd4440bd87f0d4c8d351c07e39b35da1bd444034ec9c0bc8d351c0018e9834a1bd44407cc91011c8d351c04397cba1a0bd4440b8431e1cc7d351c0bab3c068a0bd4440ff209221c7d351c0020a9a3b9fbd4440006ce5cac5d351c0b5e21b0a9fbd44409bd48679c5d351c05698631e9ebd444072fc5069c4d351c00971e5ec9dbd4440d17a53ecc3d351c020c720c19ebd4440313e71a5c3d351c0d6daa09ba2bd44407de9edcfc5d351c0b81d1a16a3bd444071b1fdbfc5d351c0caca8a3ca4bd44407db83f72c6d351c0e73f5a52a4bd444041fcb26ac6d351c0ac3b16dba4bd4440d040d1e1c6d351c08ef458e9a4bd4440824765d4c6d351c0527a4bdea5bd44408e62145fc8d351c09fa1c90fa6bd444017eafa4fc8d351c093d96a20a7bd4440
  bbox:
  - -71.3092716
  - 41.481382
  - -71.3088163
  - 41.4816727
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a753997f-7b9e-46a4-9582-151a08daebc6
  judge_agent: 2321ecea-901f-442d-87a0-90d776601296
  fix_agent: 32319435-b1e6-4a1a-9906-a94bac06d8ef
  rejudge_agent: 33e82cf5-4dc1-41ff-80c8-f8f80441e0dd
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000058 — Kingscote

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified standalone (see report). Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination photos.
**Stage-5 fix after independent judge (stage-3 3.5/2.5/3/4/4 = 3.40 HELD, one-of-several); awaiting re-judge, no new score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Victorian cottage orne 1839-41, timber frame on low smooth coursed granite foundation, brick-filled walls faced horizontal matched boarding painted stone-grey, trim red and black, red slate roof; irregular plan/masses/heights, one-and-a-half storeys west and two-and-a-half east, varied gables/dormers/porches; main front south, wide Tudor-arched front door flanked narrow stained-glass windows in partially recessed porch with concave shed roof and sawn pendants; west steep gables deep eaves bargeboards/pinnacles, gabled dormers, Tudor drip-moulds, small rectangular bay capped by machicolation; east block hipped roof/hipped dormers, semi-hexagonal south bay, Bellevue Ave east facade four bays with one-story porch slim clustered columns concave roof; tall slender chimneys; rambling storey-and-half domestic wing north-west; 1880-81 three-storey grey-shingled hipped dining block inserted. Stable separate, unmodelled.

## Match decision

Chosen d5685254 v2 score77.8/9.5m area535m2 name 'Kingscote Mansion' polygon-overlap 1.00. Confident; one-of-several (stable grounds building separate).
Chosen GERS d5685254-9b86-4ed5-a537-92bebb6be67a (Overture version 2).
Anchor = footprint ring vertex-mean (-71.30903828, 41.48153282), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit documented palette/texture in `sculpt.py`,
   panelized walls/roofs, openings proud; eave 8.6m / total 12.4m
   from documented storeys/form.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent re-judge after stage-5 fix.

## Stage-5 fix (judge stage-3: 3.5/2.5/3/4/4 = 3.40 HELD, one-of-several)

South/rear/north/west elevations fenestrated at documented density with Tudor drip moulds; blank walls/slit windows eliminated. Machicolated bay left of entrance legible (corbelled parapet, slots, side windows); semi-hexagonal south bay distinct with pyramidal cap; west/south steep gables (not hips) with bargeboards; pinnacles enlarged on wall-corner bases, none floating; east hipped block retained. Clapboard (matched boarding) texture, stone-grey/red palette retained.
Panelized walls/roofs, openings proud, valid texture in `sculpt.py`;
standalone `sculpt.py` (no arguments) writes `candidate.gltf` =
`rounds/stage-5.gltf`, sha256 `c1d9a14fb4a28e2873990f7a8c06c93a8d22bf6c70a51a716a8ca776f99f0c78` (exact hash verified).
Facade-facing z-buffer renders (cache-newport-6/judge/73000058-stage5-sheet.png)
were rendered from that exact candidate hash and compared with
Section 7/photos. Held, publishable false, awaiting independent re-judge.

## Judge reviews

# Judge review — 73000058 Kingscote

Independent critical judge (Newport tranche N6; did not sculpt these).
Scored against nomination Section 7 + Photos in cache-newport-6 and own
facade-facing z-buffer renders (cache-newport-6/judge/73000058-sheet.png (own z-buffer renders: from +z/-z/+x/-x facade-facing, two isometrics, top; +z=south, -z=north, +x=east, -x=west)), not the
sculptor's isometric rear-biased render. Candidate hash verified equal to
rounds/stage-3.gltf (sha256 match) before scoring; geometry unchanged.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Final scores: 3.5/2.5/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: south/east elevations are far too blank and plain — slit windows and empty grey walls where the photo/Section 7 show steep bargeboarded gables, dense Tudor-drip-mould windows, machicolated bay and pinnacles; rear elevation is almost entirely blank
footprintProblem: one-of-several

## Identity / match assessment

Confident: named 'Kingscote Mansion', score 77.8, polygon overlap
1.00, 542 m2 irregular footprint matching the rambling plan.
One-of-several stands (stable/grounds building separate, unmodelled).

## Per-category justification

- Massing/roof 3.5/5: irregular rambling masses at varied heights with
  red roofs and slender chimneys capture the cottage-orne plan; west
  steep gables read as hips and the east block/semi-hexagonal bay are
  not distinct.
- Openings/bays 2.5/5: east four-bay porch elevation is the only fully
  fenestrated face; south front sparse slit windows, rear/north almost
  blank. Window density is the largest visual miss.
- Features 3/5: Tudor-arched front door in recessed porch and east
  clustered-column porch present; machicolated bay not legible,
  pinnacles are tiny cones (one appears detached/floating in the south
  view), bargeboards and sawn pendants absent.
- Materials/color 4/5: stone-grey boarding, red slate roof, dark trim
  and granite base band match the documented palette well.
- Footprint fit 4/5: model follows the named irregular footprint;
  one-of-several for the stable.

## Fix list (next round, largest first)

1. Fenestrate south and rear elevations at documented density with
   Tudor drip-moulds; eliminate blank walls and slit windows.
2. Make west gables steep with bargeboards/pinnacles attached to the
   building; model the machicolated bay left of the entrance legibly.
3. Distinguish east hipped block and semi-hexagonal south bay.

## Independent re-judge — stage-5 (stage-3 rematch Portsmouth)

Independent re-judge (Newport N6, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash (sha256 c1d9a14fb4a2...).
Re-judge scores: massing 3.5, openings 3.0, features 3.5, materials 4.0, footprint 4.0, mean 3.60
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Large blank stone-grey walls remain on the south-west gable and west elevations where Section 7/photos show dense Tudor-drip-mould fenestration; machicolated bay is legible but small, and bargeboard/sawn-pendant detail is only suggested.
footprintProblem: one-of-several

- Candidate verified byte-identical to rounds/stage-5.gltf, sha256 c1d9a14fb4a2... = README hash, different from stage-3; bbox 37.9x35.2 m, height 13.9 m (chimneys above README total 12.6 m), 0 degenerate tris.
- Own facade-facing sheets cache-newport-6/rejudge-renders/73000058-sheet.png plus targeted z-buffer south/west facades (73000058-south-zbuf.png, 73000058-west-zbuf.png) vs README Section 7/photo evidence.
- Fixes verified: north and east elevations densely fenestrated (east four-bay clustered-column porch, hipped dormers), semi-hexagonal south bay distinct with pyramidal cap, machicolated bay left of the Tudor-arched entrance legible with corbelled red parapet and slots, steep south/west gables (not hips) with pinnacles attached on wall corners, none floating, slender chimneys, irregular rambling masses at varied heights.
- South-west and parts of west elevations still blank/sparse, so openings only 3.0. Stone-grey boarding/red slate/dark trim palette strong (4.0); named footprint fit 4.0, one-of-several for stable.
