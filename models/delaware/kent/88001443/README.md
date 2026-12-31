---
nrhp_ref: '88001443'
name: Palmer Home
state: delaware
county: kent
city: Dover
address: 115 American Ave.
gers_id: d4aa2aed-133c-41ac-88c7-2ff97bf4a5cd
overture_version: 2
status: finished
lon: -75.52497052222222
lat: 39.16388775555556
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001443.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001443.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001443
anchor:
  lon: -75.52497052222222
  lat: 39.16388775555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e8e0f48997e152c056b4de14fb9443408eacfc3298e152c0787e5182fe944340b661b94a9ce152c002b04b9efc944340f83f76cd9ae152c09b8d3adff494434082154ca198e152c0828debdff59443405edd0c9299e152c05c5da9c2fa9443405ee0a8cb98e152c0bbef181efb94434064ce8eaf98e152c02778f98cfa944340e8e0f48997e152c056b4de14fb944340
  bbox:
  - -75.5251643
  - 39.1637229
  - -75.5248742
  - 39.164017
publishable: true
held_reason: null
footprint_problem: none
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
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001443 — Palmer Home

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Evidence: NPS Text Sec.7 + Photos pp.1,3,5 viewed. 1907 eight-bay 2.5-story gable-roofed brick Colonial Revival home for the aged, moulded cornice with returns, paired partially-exterior brick chimneys at each main gable end, exterior chimney on rear wing gable, four pedimented 6/6 dormers on facade, 6/6 sash, Palladian window over main entrance, hip-roofed front porch with Doric columns/square balustrade, pedimented cross gable over entrance, brick water table/belt course/quoins; 1930 two-story flat-roofed south/east addition repeating detail; rear (west/south) 2.5-story wing with screened porch (Photo p.5). MATCH: top candidate, dist 4.1m, 446m2 complex OSM polygon = main block (u-14.1..8.4,v2.2..12.3) + west rear wing (u-13.3..-1.7,v-15.3..2.2); east flat wing modelled u5..8.5. Front porch projects beyond footprint (not in OSM polygon), documented. Anchor unverified.
Frame u at 15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above.

Identity confidence: confident - top candidate 4.1m from NRHP point, complex polygon decomposes exactly into main+rear wing in uv frame. Chosen GERS d4aa2aed-133c-41ac-88c7-2ff97bf4a5cd v2,
score 35.9, dist 4.1 m, area 446.0 m2,
Overture height 5.993735313415527, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None,
evidence ['dist 4.1m']. NRHP point [-75.52502934799998, 39.164029380000045] (never the anchor).
Anchor = footprint ring vertex-mean (-75.52497052222222, 39.16388775555556), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/tower detail as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.6 m. Eave 7.2/ridge 10.4m main (2.5 story, Photos pp.1,3), flat east wing 7.4m, rear wing eave 6.8/ridge 9.4m, chimneys 10.6m; Overture height 5.99m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.
Render-checked with `pipeline/render_gltf_png.py` against the nomination
photos; the isometric renderer ignores wall texture and shards some
arched/lancet openings.

## Uncertainties

Anchor unverified. See MATCH note in Evidence for footprint decomposition /
reassignment / merged-complex flags where applicable.

## Stage 5 (fix round)
Judge's largest discrepancy fixed: single gable-end chimneys replaced with
paired partially-exterior brick chimneys (full height, w 0.95 m) flanking the
central double windows at each main gable end (u=-14.05 and 4.95, v=4.7/9.8),
per Text Sec.7 and Photos pp.1,3; rear-wing chimney unchanged. The solid navy
screened rear porch box was rebuilt as a screened porch per Photo p.5: trim
knee wall, slender posts/mullions, segmented screen panels and a flat roof
slab. Related documented detail added: brick water-table band and alternating
long/short brick quoins at the main/addition corners. No bay/window rhythm or
silhouette changes beyond the flagged chimneys/porch. Render-checked against
Photos pp.1,3,5: both chimney pairs and the framed screened porch read
clearly. candidate.gltf = rounds/stage-5.gltf (byte-identical), 480,028 bytes,
3,276 triangles.

## Judge reviews

# Judge — 88001443

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Paired partially-exterior chimneys at each main gable end are modelled as single chimneys, and the screened rear porch is a solid navy box.
footprintProblem: none

Identity: confident — top candidate 4.1 m from NRHP point, complex OSM polygon decomposes into main block plus rear wing at 115 American Ave.
Massing/roof 3.5: eight-bay 2.5-story gabled main, 1930 flat-roofed east addition, rear wing, cross gable over entrance and hip porch roof all present; porch projects beyond footprint as documented. Openings/bays 3.5: regular eight-bay 6/6 rhythm, four pedimented dormers and Palladian window over entrance, though entrance bay also carries a regular window pair. Features 3.0: dormers, belt course, columns/balustrade present; paired gable-end chimneys reduced to singles, quoins/water table absent, screened porch is a solid dark-accent box unlike the glazed/screened porch in photo p.5. Materials/color 3.5: brick with dark shingle roof plausible. Footprint fit 3.5: decomposition fits polygon well. Regression/detail: windows regular; chimney pairing and porch material are silhouette/detail failures.

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt), candidate.gltf rendered with pipeline/render_gltf_png.py and compared with cached NPS nomination text/photos.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Screened rear porch is improved but still dark flat-roofed screen panels, versus the light-framed sloped-roof screened porch in Photo p.5.
footprintProblem: none
Justification: candidate.gltf verified byte-identical to rounds/stage-5.gltf and rendered with pipeline/render_gltf_png.py against cached Photos pp.1,3,5 and Text Sec.7. Stage-5 fix addressed the prior largest discrepancy: paired partially-exterior full-height brick chimneys now flank the central double windows at both main gable ends, and the solid navy porch box is rebuilt with knee wall, posts/mullions, segmented screen panels and roof slab; documented water table and alternating quoins added (quoins read slightly chunky in render, but evidence-based, not invented complexity). Massing/roof 3.5: eight-bay 2.5-story gabled main, flat-roofed 1930 east addition, rear wing, cross gable and hip porch roof all present. Openings/bays 3.5: regular eight-bay 6/6 rhythm, four pedimented dormers, Palladian over entrance (entrance bay still also carries a regular window pair). Features 3.5: chimneys/porch/quoins/water table/belt course/columns now present, porch framing/roof still simplified. Materials/color 3.5: brick with dark shingle roof. Footprint fit 3.5: complex polygon decomposes into main plus rear wing, front porch projecting beyond footprint as documented. Regression check: no bay/window irregularity or silhouette complexity added without evidence. Identity confidence: confident — top candidate 4.1 m from NRHP point at 115 American Ave.
