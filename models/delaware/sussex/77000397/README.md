---
nrhp_ref: '77000397'
name: Marsh, Peter, House
state: delaware
county: sussex
city: Rehoboth Beach
address: 10 Dodd's Lane
gers_id: 727dfdf5-55c5-4300-9367-fa9d6196f43d
overture_version: 4
status: finished
lon: -75.085805065
lat: 38.725031205
eave_height_m: 5.4
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000397.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000397.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000397
anchor:
  lon: -75.085805065
  lat: 38.725031205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000067a3ce377dc552c02cefaa07cc5c4340023a820a7dc552c01be0dd25cc5c43407f164b917cc552c06144ec5dcd5c4340eaf7b30e7dc552c0fb5e9e29cf5c4340f6d37fd67cc552c090d6bdbacf5c4340fc3493147dc552c0423976f5cf5c434078f41a167ec552c052222ea5d35c4340bfcb56a87fc552c0dc679599d25c4340b9f715107fc552c0dcaf4c09d25c4340836e8a227fc552c0b8077cd9d15c4340b93fcd7f7ec552c08470bb86cf5c4340a7ba360a7fc552c0d8a26021ce5c4340e90885ad7ec552c0cdcccccccc5c434095383cce7ec552c014371378cc5c4340b9e3a8377ec552c087ca1a50ca5c4340d228136d7dc552c0f829d890c95c4340798489f57cc552c0ec8f8bc5ca5c434055aea6a17cc552c0b077da75ca5c4340eab298d87cc552c039132e3fcb5c43408abeccc17dc552c0aaa0fda3ca5c434067a3ce377dc552c02cefaa07cc5c4340
  bbox:
  - -75.0859166
  - 38.7249013
  - -75.085728
  - 38.7252089
footprint_problem: none
publishable: true
held_reason: null
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: 8db8abf3-b3b5-440b-8cc6-2090272ab8c6
  judge_agent: 7dcc6106-2f7d-469f-ac42-57a23520434b
  fix_agent: 1ee56f44-cd07-492d-a8b8-4b7bc39359dd
  rejudge_agent: 0e5a946a-9238-49fc-b99a-e350cde20d4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000397 — Marsh, Peter, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7 p.3; Photos pp.1-12 (exterior facade from west p.1 only; rest interiors). Form: Cypress-shingle range N-S: 20c 2-bay 2-storey wing + garage north, 2-bay 2-storey-and-attic 18c main centre, 1.5-storey kitchen wing + 1-storey addition south, box cornices, interior end chimneys, 6/6 windows, east screened/dining porches.
Full quoted specifics are in the `sculpt.py` docstring. No Mapillary used
(NPS photos sufficient for principal elevations; unseen elevations follow
documented bay rhythm and are labelled inference there).

## Match decision

Chosen 727dfdf5-55c5-4300-9367-fa9d6196f43d v4, score 37.4, dist 2.6 m, area 270.3 m2; next 92efc75a score 13.9 dist 26.1 m rejected by margin. No Overture name - identity assumptive, supported by N-S multi-wing plan matching Section 7 sequence. Anchor unverified.
Anchor = footprint ring vertex-mean (-75.085805065, 38.725031205), never the NRHP point
[-75.08590329099997, 38.72505409000007]. Overture release 2026-12-16.0, sources ['Microsoft ML Buildings'],
name None, height 5.555533409118652.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays, dormers/chimneys/porch/tower
   features per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle), cornices/bands,
   brackets/shutters/awnings as documented.

Heights: eave 5.4 m, total 8.2 m. Main eave 5.4/ridge 8.2m from two-storey-and-attic proportion Photo p.1; Overture height 5.56m approx eave, not total.
Uncertainties: none major; ML outline irregular at porches; see match decision. Status held pending
independent judge (finalize sets finished/held).

## Stage 5 fix round (judge HELD 3.2)
Largest discrepancy addressed: both east porches enclosed — screened
porch east of kitchen gets dark screen walls (roof material; this
palette's accent is pale) with framing columns and a door gap, and the
enclosed dining porch east of the chamber gets full walls, roof slab
and glazing on east/north/south. East/back elevations regularised:
2-bay east main on both floors, 2-bay north-wing east on both floors,
kitchen east pair, garage east/north/west-flanking windows and cornice
band (garage no longer a blank mass), south-addition east/south windows.
Render checked vs Photo p.1 / Section 7: porches read enclosed, bay
rhythm regular on the east elevation shown by the render tool.

## Judge reviews

# Judge — 77000397 Marsh, Peter, House (independent, did not sculpt)

Final scores: 3.5/3.0/2.5/3.5/3.5 = 3.2
Verdict: HELD
Largest discrepancy: East screened/dining porches are only roof slabs/posts with no enclosure, and east/back elevations are largely blank versus the documented porches and 6/6-window rhythm.
footprintProblem: none

- Massing/roof 3.5: N-S range sequence (20c wing + garage north, 2-storey-and-attic main centre, 1.5-storey kitchen + 1-storey addition south) matches Section 7 and west facade photo p.1; north garage block reads as a large blank mass in render.
- Openings/bays 3.0: Regular 2-bay west main and north-wing windows and kitchen-wing entrance per photo/text; east elevation sparse, no regular bay rhythm on garage/kitchen backs.
- Features 2.5: Box cornices and interior end chimneys present; screened porch east of kitchen and enclosed dining porch east of chamber unbuilt beyond slabs/posts, no screens/glazing.
- Materials/color 3.5: Brown cypress-shingle texture/palette and shingled pitched roofs match photo p.1 (render tool ignores wall texture, judged from sculpt palette).
- Footprint fit 3.5: 270.3 m2 footprint, 2.6 m distance, large margin over next candidate (37.4 vs 13.9) and long N-S multi-wing plan fits Section 7; ML outline irregular at porches.
- Identity: Assumptive (no Overture name/address) but well supported by margin and plan sequence; anchor unverified.

## Re-Judge (independent, stage-5, did not sculpt or fix)
Re-Judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: East/back elevations are regularised inference (only west facade Photo p.1) and one screened-porch screen segment renders pale (accent) against the dark screens.
footprintProblem: none

Stage-5 fix assessment: fixed the initial largest discrepancy. Both east porches now enclosed in the fresh render — screened porch east of kitchen with dark screen walls, framing columns and door gap, enclosed dining porch east of chamber with full walls, roof slab and east/north/south glazing (were roof slabs/posts only). East/back elevations regularised: 2-bay east main and north wing on both floors, kitchen east pair, garage east/north/west-flanking windows + cornice band so garage no longer reads as a blank mass, south-addition windows added. Massing 3.5 (N-S range: north 20c wing+garage, 2-storey-and-attic main, 1.5-storey kitchen + 1-storey addition south, per Section 7/Photo p.1), openings 3.5 (regular 2-bay rhythm, 6/6 windows; unseen elevations labelled inference), features 3.5 (box cornices, interior end chimneys, enclosed porches), materials 3.5 (brown cypress-shingle palette, shingled pitched roofs; render ignores wall texture), footprint 3.5 (270.3 m2, 2.6 m, large margin 37.4 vs 13.9, long N-S plan fits Section 7; ML outline irregular at porches). No regression/complexity without evidence; window regularity and chimney silhouette checked. Mean 3.50, none <3, footprint >=3: PASS.
