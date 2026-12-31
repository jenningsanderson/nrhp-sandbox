---
nrhp_ref: '82002340'
name: Curtis Paper Mill Workers' Houses
state: delaware
county: new_castle
city: Newark
address: 284-298 Curtis Lane
gers_id: 6751c36b-7350-4ad0-9712-e2161bfbde49
overture_version: 2
status: finished
lon: -75.74886404615384
lat: 39.690726738461535
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002340
anchor:
  lon: -75.74886404615384
  lat: 39.690726738461535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e50f6157eeef52c075e789e76cd843401af27453efef52c0fb67bc6367d84340ce435cefedef52c0487bcdbc66d84340fdb0efd4edef52c0c5b01e5267d8434039fdeabbecef52c0dd68b6e166d843402864e76decef52c07150679368d843406995f48bedef52c0f45c95fa68d843400a319754edef52c0ca4d79196ad84340e65d503aecef52c0178f9c9669d84340e7012cf2ebef52c0dbfae93f6bd8434027333910edef52c0c94741a66bd84340873b72ffecef52c0ec7948426cd84340e50f6157eeef52c075e789e76cd84340
  bbox:
  - -75.7489823
  - 39.6906353
  - -75.7487157
  - 39.6911319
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

# 82002340 — Curtis Paper Mill Workers' Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Evidence

Evidence: NPS Text Sec.7 + Photos 33-39 viewed. Three 2.5-story frame/weatherboard buildings on
stone rubble foundations, 6/6 sash (2/2 at No.298), interior chimneys, shed-roof frame porches at
central entries, 1-story rear sheds per unit. South building 284/286+288/290 (four units) with two
cross gables, pair of end windows over each entry; middle 294/296 (two units) continuous gable
parallel to Curtis Lane; north No.298 superintendent's house, 3-bay north facade, portico with
scroll brackets, SW porch, east 1-story addition. MATCH REASSIGNED (all three): matches-file top
candidate 99baf4d2 (score 49.6, dist 20.4 m, 201.6 m2) sits ~240 m SW of the houses -- NRHP
point/polygon are displaced. Chosen the three Overture footprints actually named 'Curtis Paper Mill
Workers' Houses' at Curtis Lane (39.6908,-75.7489): 6751c36b v2 214.5 m2 (south, four-unit),
def902c4 v2 192.3 m2 (middle), 8480c1d8 v2 134.0 m2 (north superintendent). Identity confident by
exact name x3 + form/size order. Anchor = primary (south) ring vertex-mean, unverified.

## Match decision

REASSIGNED: top candidate 99baf4d2 score 49.6/dist 20.4 m/201.6 m2 rejected (displaced NRHP point/polygon ~240 m SW). Chosen three footprints named 'Curtis Paper Mill Workers' Houses': 6751c36b v2 214.5 m2 south four-unit, def902c4 v2 192.3 m2 middle two-unit, 8480c1d8 v2 134.0 m2 north superintendent. Primary GERS in front matter = south building; all three in FOOTPRINTS.
NRHP point [-75.7508997273333, 39.68927833933338] (never the anchor). Anchor = primary footprint
ring vertex-mean (-75.74886404615384, 39.690726738461535), unverified.
Footprint problem: three separate buildings in one model; south rear sheds split by footprint notch; anchor = south ring vertex-mean.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.8 m. Eave 6.0 m (2.5 stories), ridge 8.8 m from Photos 33-39; Overture heights 4.2-4.9 m are below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments.

## Uncertainties

- three separate buildings in one model; south rear sheds split by footprint notch; anchor = south ring vertex-mean.
- Heights are photo-proportion estimates; Overture height (where present)
  is recorded in the match evidence and not used as total height.
- Pending independent judge; status held, quality not yet scored.

## Stage-5 fix (NF20)

Judge's largest discrepancy addressed: rear/east elevations opened up with the
documented regular sash rhythm — upper sash on main east walls above the rear
sheds, shed windows + rear doors + end windows on south and middle rows;
middle row's 1-story rear sheds and No.298's east 1-story addition carved out
of their merged footprint rectangles as true 1-story shed-roof additions with
openings (upper sash above them). Gable ends given both floors; south cross
gables enlarged/projecting. Candidate = stage-5 (`rounds/stage-5.gltf`),
render checked. JUDGE.md/index untouched; re-judge pending.

## Judge reviews

# Judge review — 82002340 Curtis Paper Mill Workers' Houses (NJ20, separate critical judge, did not sculpt)

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Rear/east elevations are almost entirely blank — the middle row is a featureless long wall and the south rear sheds render as hip-roofed boxes, not 1-story shed additions with openings.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident (reassigned, 3 footprints) — displaced NRHP point rejected; three Overture footprints actually named 'Curtis Paper Mill Workers' Houses' on Curtis Lane in correct south four-unit / middle two-unit / north superintendent order and sizes.

Justification: NPS Text Sec.7 + Photos 33-39 (cache-NC18) viewed; candidate rendered to judge-scratch-NJ20/82002340-render.png and viewed. Massing 3.5: three 2.5-story gabled frame rows south-to-north with rear sheds and superintendent house correctly ordered; south cross gables render as small roof triangles rather than projecting cross gables, rear sheds hip-like. Openings 3.0: west fronts have regular 6/6-type sash and central doors per text/photos, superintendent 3-bay north front present; east/rear and gable-end openings largely missing, so regularity collapses on unseen sides. Features 3.0: shed porches at entries, north portico, SW porch and interior chimneys present; scroll brackets, stone rubble foundation reading and east 1-story addition to No.298 absent/absorbed. Materials 3.5: weatherboard wall texture averages ~(0.88,0.86,0.81), matching WALL (0.88,0.86,0.80) white weatherboard (textured, baseColorFactor null); roof (0.38,0.36,0.34) and cream trim plausible. Footprint 3.5: all three footprints used and south notch/sheds approximated; anchor is south ring only and No.298 addition is merged into its rectangle.

## Re-judge NR17 (separate judge, did not sculpt/fix; stage-5)
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Scroll brackets and rubble-foundation reading remain absent, and south cross gables still read small against the long gabled rows.
footprintProblem: none
Justification: Candidate (=rounds/stage-5.gltf, cmp clean) rendered to judge-scratch-NR17 and compared with cache-NC18 Photos 33-39 + prior JUDGE.md. Stage-5 fix verified: rear/east elevations now carry regular upper sash, shed windows/rear doors/end windows; middle-row sheds and No.298 east addition are true 1-story shed-roof additions, no longer blank/hip boxes; no regression in west fronts or superintendent house order. Materials palette: weatherboard texture, WALL [0.88,0.86,0.80] white, roof [0.38,0.36,0.34], trim [0.88,0.83,0.72] (wall baseColorFactor null, textured). All three footprints used. Identity: confident (reassigned, 3 named footprints), as prior judge.
