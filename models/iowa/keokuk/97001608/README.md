---
nrhp_ref: '97001608'
name: Singmaster, C.F. and Mary, House
state: iowa
county: Keokuk
city: Keota
address: 32263 190th St.
gers_id: 8394db4f-5add-4e8e-8949-e26c671068cb
status: held
held_reason: "independent re-judge stage-5 mean 3.20 below pass bar/gate; Cross-gable intent improved and dormer X largely gone, but roof still reads as intersecting flattened masses with huge blank white gable triangles; south dormers unequal in size/pl"
footprint_problem: none
lon: -91.98050041
lat: 41.38163076
eave_height_m: 7.9
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001608.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001608.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001608
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "independent re-judge stage-5 mean 3.20 below pass bar/gate; Cross-gable intent improved and dormer X largely gone, but roof still reads as intersecting flattened masses with huge blank white gable triangles; south dormers unequal in size/pl"
  review_status: "independent re-judge stage-5 (did not sculpt), 2026-12-31; see Re-Judge section below"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -91.98050041
  lat: 41.38163076
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
publishable: false
---

# 97001608 - Singmaster, C.F. and Mary, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean standalone final script). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix, = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
photos. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **HELD** independent re-judge stage-5 complete, HELD (see Re-Judge) (render: SW (south front + west, photo viewpoint)). NPS Text+Photos cache-first in iowa nps-cache (paced sequential
fetch 2026-12-31, no 429); Mapillary not needed.

## Evidence (nomination Section 7 read; photos viewed)

1893 Maplehurst, large 2.5-storey Colonial Revival house, irregular plan approx 60x80 ft, faces south, cross-gabled roof (asphalt), two gabled dormers with pediments on south, boxed eave with wide dentil trim band repeated on gable ends/dormers, lapped horizontal board siding, 74 double-hung sash (south 15-pane 6/9, three in semi-hexagonal second-storey bay), main entrance centred south protruding slightly with panelled door/elliptical fanlight/sidelights, west five wall surfaces with semi-hexagonal first-floor bay with oriel roof and dominant decorated exterior chimney at southern end of west side, small circular west window, central interior ridge chimney, east three doors/screened porch/rear porch, stone/concrete foundation. Photos: white house, south dormer gables, porches, chimneys.

## Match decision / footprintProblem

Footprint bbox 16.8x21.4 m vs nomination approx 18.3x24.4 m (60x80 ft) irregular plan; area 290 m2 consistent with irregular insets, point-in-footprint, south front. footprintProblem: none. Anchor = footprint ring vertex-mean
(-91.98050041, 41.38163076), unverified; placement never uses the
NRHP locator point. Coordinator to update index status/anchor/
footprintProblem from this README (index not touched here).

## Stages

1. Massing: footprint/nomination-locked volumes, roof forms, towers/porches/bays as evidenced.
2. Openings/features: doors/windows/bays/dormers at nomination bay counts, regular strip-built sash (no bowtie/X).
3. Materials/refinement: bands, foundation, brackets/dentils, sign/plaque/emblem ticks.

## Palette / heights

Wall [0.9, 0.87, 0.8, 1], roof [0.34, 0.33, 0.32, 1], accent [0.26, 0.33, 0.4, 1], texture
clapboard. Eave 7.9 m, total 11.6 m.

## Stage 5 fix (per JUDGE.md, re-judged below)

Rebuilt roof as legible cross gables: main ridge lowered to 11.0 m, cross gable now rises from eave (7.9 m) to 11.6 m ridge with south gable triangle (white upper box removed, was the flattened hip mass); dormers enlarged (2.2 m wide, pedimented, trim band) with bespoke regular sash, X glazing gone; dentil bracket bowties removed (band remains); south semi-hex bay and west oriel bay given hipped caps (were flat slabs); east screened porch given posts + frieze (not in SW render, verify in package); west chimney tapered in three lifts with trim bands, cap and flue. Re-rendered SW.

## Gaps

- Wrap-around porch removed 1950s / screened porch simplified; 74 windows represented by regular bays, not counted individually; interior woodwork not modelled; east porch form simplified from text/photo.
- Interior, unseen elevations (labelled undocumented where photos do not
  cover them), and fine ornament are simplified; no photo textures.
- Stage-5 independently re-judged below: status **HELD**, scores in front matter are the re-judge scores.

## Re-Judge (independent, stage-5, 2026-12-31)

Independent re-judge (did not sculpt); render.png (stage-5) viewed against
nomination evidence in this README/JUDGE.md. Pass = mean >= 3.5, no category
< 3, footprint fit >= 3; identity gates hold. No sculpt/index/JUDGE edits.

| Category | Score |
|---|---|
| Massing/roof | 3.0 |
| Openings/bays | 3.0 |
| Features | 3.0 |
| Materials/color | 3.5 |
| Footprint fit | 3.5 |
| **Mean** | **3.20** |

Verdict: **HELD** (publishable: false, footprint_problem: none).

Largest discrepancy: Cross-gable intent improved and dormer X largely gone, but roof still reads as intersecting flattened masses with huge blank white gable triangles; south dormers unequal in size/placement, west semi-hex bay is blank under its cap, south bay/canopy flat, and tapered west chimney remains an oversize blank shaft with odd dark cap.

Next fix: Clarify main vs cross ridge heights/valleys, equalise pedimented south dormers, glaze semi-hex/oriel bays, articulate screened porch in a render that shows it, slim/detail west chimney and remove dark cap artefact.

Regression/detail: dentil bowties removed (improvement); window sizes/rhythm still irregular and blank gable/bay surfaces are detail regressions vs photo. Chimneys/dormers present in silhouette.
