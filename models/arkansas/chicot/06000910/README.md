---
nrhp_ref: 06000910
name: Eudora City Hall
state: arkansas
county: chicot
city: Eudora
address: 239 S. Main St.
gers_id: bdb63763-29ce-43d5-9f37-bf1976ebbfeb
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity held: merged 1050m2 footprint, sub-mass modelled'
lon: -91.26165264
lat: 33.1104615
eave_height_m: 7.4
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000910
sculpt: sculpt.py
anchor:
  lon: -91.26165264
  lat: 33.1104615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001bb226bbbed056c0179348ec248e40403f15dcb4bed056c0c25a6bde278e404003af3b82c0d056c0bc557ce8278e404015ec1a88c0d056c070c4a409258e4040973d6425c1d056c0c3c2ff0c258e404002959636c1d056c0d432ada81c8e4040b20a4048bbd056c092431f871c8e404047b30d37bbd056c0239d26d8248e40401bb226bbbed056c0179348ec248e4040
  bbox:
  - -91.2617928
  - 33.1102456
  - -91.2614267
  - 33.1105929
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; identity held: merged 1050m2 footprint, sub-mass modelled'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000910 — Eudora City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Nomination Text PDF read (Section 7); Photos PDF is a placeholder / not
separately digitized, so no photo claims are made beyond the text description.
1930s Art Deco two-story city hall, yellow brick front / red brick sides+rear, flat roof with parapet, cast-concrete foundation, 6/6 double-hung wood windows, west front three bays: northernmost bay main entrance (plate-glass door, sidelights, transom 'CITY HALL 239', fluted pilasters, rosette panels, pentagonal stacked-V panel) projecting slightly, center bay triple 6/6 band on 1st floor, southern bay large entrance, single 6/6 above each bay with 'CITY HALL' stone panel and chevron pilaster caps, south facade blank, rear/east five bays with 6/6 windows and a metal door.

## Match decision

Chosen score 38.9, dist 1.1m, area 1050.1m2, but footprint is merged/oversize (34x38m) for a 3-bay-front 2-story hall; modelled the documented 19x20m west-front portion within it. identity_held: merged footprint, sub-mass placement inferred from NRHP point at west edge.
Chosen GERS `bdb63763-29ce-43d5-9f37-bf1976ebbfeb` v2, candidate score 38.9,
dist 1.1 m from its source record point, area 1050.1 m²,
sources OpenStreetMap, Microsoft ML Buildings. Anchor = footprint ring vertex-mean
(-91.26165264, 33.1104615), never the NRHP point [-91.26180194499995, 33.11044239700004].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 19×20 m
   on footprint axes (u at 90°, front at +v), roof form per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7.
3. Refinement: bands/cornices, chimneys, porch/tower/sign bands as documented;
   lettering not modelled.

Heights eave 7.4 m / total 7.9 m from nomination form and
story count. Wall [0.72, 0.58, 0.38, 1], roof [0.28, 0.27, 0.26, 1], accent [0.8, 0.76, 0.68, 1],
texture brick. Gaps/inference are flagged in held_reason, the match
decision and the evidence paragraph; unseen elevations follow the documented
rhythm. Mapillary not used except where noted in evidence.

## Judge reviews

# Judge review — 06000910 (Chicot County, Arkansas)

Independent judge (separate agent, not the sculptor), tranche ar-chicot-judge.
Evidence: nomination Section 7 from sculptor cache `cache-chicot/06000910-Text.txt`
(Photos PDF is a placeholder/not separately digitized),
README/sculpt.py evidence summary, and render of `candidate.gltf`
(`pipeline/render_gltf_png.py`). Note: the render shows wall material as a
default tan because the wall colour is carried by texture, so materials are
scored from the documented palette/texture, not the render tint.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: merged 1,050 m2 footprint modelled as a near-square 19x20 m sub-mass whose depth/placement is inferred, so the hall reads too deep and blocky for a three-bay front
footprintProblem: merged

## Critique

Two-story flat-roof/parapet form, three-bay west front (two entrances, central triple window band, single 6/6 above each bay), stone course, CITY HALL panel, pilasters and entrance panel are present. Rear five-bay rhythm is modelled but a rear door overlaps a window bay, and side windows are added without clear Section 7 support while the documented blank south wall is respected. Single yellow-brick wall material loses the documented red-brick sides/rear. Sidelights, transom lettering and rosette/chevron detail are simplified away.

## Regression / detail check

Window regularity: front/rear rhythm regular; rear door/window overlap is a defect. Silhouette: parapet correct, no invented tower/dormer/chimney; signage panel blank.
