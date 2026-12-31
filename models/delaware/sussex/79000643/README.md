---
nrhp_ref: '79000643'
name: Capt. Ebe Chandler House
state: delaware
county: sussex
city: Frankford
address: Main and Reed Sts.
gers_id: bbe40712-9df8-4915-94ad-9bbb12bbc7c4
overture_version: 4
status: held
lon: -75.23337073
lat: 38.517215625
eave_height_m: 7.0
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000643.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000643.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000643
anchor:
  lon: -75.23337073
  lat: 38.517215625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000967db2bdf1ce52c045b29135344243402bf5d14ef2ce52c0a508ba073242434025f0e258f2ce52c0c3c5408d31424340662728eaf1ce52c0a550717731424340a9eedb5af0ce52c07c8f4479304243404f029b73f0ce52c0f90c4d7e3042434092f76008efce52c08280c6962f42434039c9a024eece52c0e60bb501334243409ebfbff7edce52c01a75633035424340935c59fdecce52c0cd4de5fe3442434081ac4c9decce52c09d95fe6f3642434087b13b93ecce52c06796a9ee364243409f3825c5ecce52c07f068a0e37424340566c825eeece52c04fde115f37424340154c46dfeece52c0df14fb7035424340d9ba2fc2efce52c0738c1a0236424340e50929e4efce52c0c1cd3d7f35424340ccc4beaef0ce52c04a0d6d00364243401f36470cf1ce52c074c0649934424340e490c316f1ce52c09882da1434424340967db2bdf1ce52c045b2913534424340
  bbox:
  - -75.2335417
  - 38.5170773
  - -75.2331894
  - 38.5173148
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 32aa2aba-c63d-415a-9137-d496c17638be
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: e593d711-3acc-4b4b-897d-28d3f84573d2
  rejudge_agent: 9d6b4aae-b04b-4cb7-b295-c874ba56c193
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000643 — Capt. Ebe Chandler House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Sec.7: 'two-and-a-half story, six-bay, double-pile, gable-roofed Victorian Gothic'; 'front of the large gable roof is broken by two massive cross gables... Each gable end is pierced by two lancet windows and each of the front cross gables has one lancet window'; 'six windows across the second-floor front and the four windows in each gable end'; 'one-story porch extends across all six bays of the front and halfway back along each side'; 'corner gazebos... octagonal... tent roofs... crowned with tower finials. Each panel... tiny gable dormer'; rear 'shed-roofed one-story wing' + 'one-bay second floor bathroom addition... flat roof'; 'All siding is narrow weatherboard', asphalt shingle roofs. Photos 1 (NW end+front), 2 (SE end+rear), 3 entry/cross gable, 4 SE gazebo.

Match decision: Top candidate chosen: GERS bbe40712-9df8-4915-94ad-9bbb12bbc7c4 v4, score 90.0 point-in-footprint, dist 0.0 m, area 387.4 m2, Overture height 6.69 m. ML outline is oversize/merged to NE (rear wing/outbuildings/trees); main house + porch + gazebos placed on SW/front portion aligned to footprint front edge and NRHP point, NE lobe not built as house mass. Footprint problem: merged/oversize, anchor unverified.
Identity confidence: confident — point-in-footprint, corner lot, footprint front/gable geometry matches six-bay house; NE lobe is excess.
NRHP point [-75.23340303599997, 38.51712446300007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.23337073, 38.517215625), unverified. No Mapillary used;
NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: clapboard palette, trim bands, and documented
   features (see sculpt.py); lettering/signage not modelled.

Heights: eave 7.0 m, total 11.8 m. Eave 7.0 m (2.5 story), main ridge 11.8 m, cross-gable ridge 10.8 m, gazebo tent roofs to ~6.2 m + finials, from Photos 1-2 proportions vs 21 m six-bay front. Overture height 6.69 m approx eave.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Render checked against nomination
photos; obvious errors fixed before stage-3.

Stage 5 (fix, judge HELD 3.1): removed projecting full-height cross-gable walls
(v=-7.8) that buried the six-bay front windows; cross gables now flush with the
front wall (v=-7) breaking the main roof slope only, lancets at v=-7.05, per
Photos 1/3. Added louvered shutters flanking all six front sash (both floors),
raised gazebo tent roofs/finials (squat vs Photos 1/4), front wall built per-bay.
Render check: all six upper shuttered windows + both cross-gable lancets now read
above the porch; no other massing changed. Footprint merged/oversize NE unchanged.

## Judge reviews

# Judge review — 79000643 Capt. Ebe Chandler House (independent judge, did not sculpt)
Final scores: 3.5/2.5/3.5/3.5/2.5 = 3.1
Verdict: HELD
Largest discrepancy: Front second-floor six-bay windows are buried behind the projecting cross-gable walls (placed at v=-7.05, cross gables project to v=-7.8), so the front reads largely blank above the porch instead of six shuttered sash.
footprintProblem: merged
Justification: Massing/roof 3.5 — 2.5-story double-pile block, two front cross gables with lancets, wrap porch and octagonal corner gazebos with tent roofs/finials all present, but cross gables read dormer-like against the oversized main roof plane and gazebos are squat vs Photos 1/4. Openings/bays 2.5 — counts are coded (six front, four per gable end, attic lancets) but the front upper windows are occluded by the cross-gable projection in the render; regularity otherwise good, no regression shards beyond lancet triangulation. Features 3.5 — porch posts/railing, entry gable, frieze brackets, gazebo dormers/finials present; bargeboard/ornament simplified. Materials/color 3.5 — dark weatherboard clapboard + asphalt roof plausible vs B&W photos. Footprint fit 2.5 — 387 m2 ML outline is merged/oversize to NE; house sits on SW portion, NE lobe unbuilt, anchor unverified.
Identity: Confident — point-in-footprint (score 90), corner lot at Main/Reed, six-bay front geometry matches; excess NE lobe is rear wing/outbuildings, not a wrong building.

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Merged/oversize footprint's NE lobe remains unbuilt, with the house placed only on the SW/front portion of its rooted outline.
footprintProblem: merged
Justification: Stage-5 fix verified in render (candidate = stage-5): cross gables now flush with front wall, all six second-floor shuttered sash and both cross-gable lancets read above the porch, shutters added both floors, gazebo tent roofs/finials raised; no massing regression. Massing/openings/features/materials 3.5 — 2.5-story six-bay block, wrap porch, octagonal gazebos and dark weatherboard match Photos 1-4, ornament/bargeboard simplified and cross gables read somewhat flat against the main roof. Footprint fit stays 2.5 (<3 pass bar): 387 m2 ML outline is merged/oversize to NE and that lobe is not built as house mass. Identity: confident, point-in-footprint score 90, corner lot.
Re-judge: separate critical judge, did not sculpt/fix. Compared stage-5 render with nomination photos/text and prior JUDGE.md.
