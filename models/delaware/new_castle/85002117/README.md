---
nrhp_ref: '85002117'
name: Vail, A. M., House
state: delaware
county: new_castle
city: Odessa
address: Rt. 299
gers_id: b89b9efd-6b9c-47d1-b062-365043a44d2e
overture_version: 4
status: finished
lon: -75.7005905
lat: 39.45308675
eave_height_m: 6.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002117.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002117.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002117
anchor:
  lon: -75.7005905
  lat: 39.45308675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000978e39cfd8ec52c0522635b401ba4340de3aff76d9ec52c00de2033bfeb943401c23d923d4ec52c0d31742cefbb94340d576137cd3ec52c048e00f3fffb94340978e39cfd8ec52c0522635b401ba4340
  bbox:
  - -75.700773
  - 39.452997
  - -75.700408
  - 39.453177
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002117 — Vail, A. M., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"late Federal style dwelling with a five-bay fenestration and two-story elevation"; "timber framed and weatherboarded ... covered with asbestos shingle"; "sash windows are six-over-six light with paneled shutters on the first floor and louvered shutters on the second"; "later frame additions to the rear ... service functions"; "at each end of the gable roofed house are interior chimney piles" (Sec.7). Photos pp.3,5 viewed; barn p.1 not modelled.

Identity confidence: probable — point-in-footprint, house+service-wing rectangle vs Photos pp.3,5; no name evidence. Chosen GERS b89b9efd-6b9c-47d1-b062-365043a44d2e v4,
score 90.0, dist 0.0 m, area 356.8 m2,
Overture height 5.3649373054504395, sources ['Microsoft ML Buildings'], name None,
evidence ['point-in-footprint', 'dist 0.0m']. Top candidate was b89b9efd-6b9c-47d1-b062-365043a44d2e score 90.0,
dist 0.0 m, area 356.8 m2, name None.
NRHP point [-75.70066773099995, 39.45305778200003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7005905, 39.45308675), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: Five-bay main block west + lower in-line service wing east + end shed, filling 29x12 m merged rectangle.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (siding), trim bands,
   chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 6.0 m, total 8.8 m. Two-story five-bay main block eave 6.0/ridge 8.8 m from Photos pp.3,5; Overture height 5.36 m below ridge.
Uncertainties: Main/wing split point inferred (footprint is one rectangle, no step); wing in-line vs rear per Photo p.5 interpretation; removed Greek Revival porch not modelled; shutters not modelled; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Stage 5 fix (HELD, judge 3.2, merged footprint): rear service wing narrowed
10.8 m -> 8.0 m deep (main 12.0 m), lowered eave 5.2/ridge 7.6 -> 4.7/6.7
(main 6.0/8.8), recessed 3.2 m on the south face and near-flush at the rear
per Photo p.5; invented four-bay wing rhythm replaced by two upper windows
over a south sun porch with glazing/columns, end shed shrunk/lowered,
gable end corrected to single offset windows under two small attic windows,
pale shutters added to the south facade (Photo p.3).
Candidate = rounds/stage-5.gltf (cmp verified), render checked.

## Judge reviews

Final scores: 3.0/3.5/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: The rear service wing is modelled in-line as a near-equal second two-story house filling the merged 29x12 m rectangle, rather than the narrower lower rear addition in Photo p.5.
footprintProblem: merged

Separate critical judge NJ27; did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py to judge-scratch-NJ27 and compared with cache-NC27 Photos pp.3,5 and Section 7.
Justification: Massing/roof 3.0 — two-story five-bay gabled main block is right, but main/service/shed subdivision of one clean rectangle is inferred and the wing depth (10.8 m vs main 12 m) is unsupported. Openings/bays 3.5 — regular five-bay south facade with centre door; service-wing four-bay rhythm and paired gable-end windows are invented (photo gable end has two small attic windows over single offset windows), and shutters are omitted. Features 3.0 — end chimney piles, wing chimney, rear sun-porch strip and steps present; no other documented detail. Materials/color 3.5 — palette WALL grey-beige siding [0.78,0.76,0.70] with dark roof and white accent is plausible for weatherboard/asbestos shingle, slightly dark/tan against photos. Footprint fit 3.0 — point-in-footprint rectangle is filled, but it merges main block and additions with no step to anchor the split.
Identity: probable — point-in-footprint and house-plus-service-wing form fit Photos pp.3,5, but there is no name evidence and the in-line wing interpretation is unverified. Regularity is tidy rather than regressed; the defect is invented wing massing/bays.

## Re-judge NR22 (stage 5)
Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: The main/service-wing split of the clean merged 29x12 m rectangle is still inferred with no footprint step, and the in-line wing remains long even though now narrower, lower and recessed.
footprintProblem: merged

Independent re-judge NR22; did not sculpt or fix. Verified candidate.gltf byte-identical to rounds/stage-5.gltf (cmp), rendered candidate and stage-3 with pipeline/render_gltf_png.py, compared cache-NC27 Photos pp.3,5, Section 7, and prior JUDGE.md. Justification: Massing/roof 3.5 — five-bay two-story gabled main block (eave 6.0/ridge 8.8 m) now clearly dominates the narrowed 8.0 m-deep, lowered (4.7/6.7 m), south-recessed service wing and shrunk end shed, matching Photo p.5 far better than the near-equal second house at stage 3. Openings/bays 4.0 — regular five-bay south facade with centre door, gable end corrected to single offset windows under two small attic windows, invented four-bay wing rhythm replaced by two upper windows over the glazed sun porch; rear rhythm still inferred, no regularity regression. Features 3.5 — end chimney piles, wing chimney, sun-porch glazing/columns, steps and added pale shutters (panelled/louvered distinction not modelled); removed Greek Revival porch correctly absent. Materials/color 3.5 — scored from sculpt.py palette/texture, not the beige flat render: WALL grey-beige siding [0.78,0.76,0.70] texture siding, dark ROOF [0.30,0.30,0.32], near-white ACCENT/trim [0.92,0.92,0.90] for shutters; plausible for weatherboard/asbestos shingle, slightly dark/tan against photos. Footprint fit 3.0 — point-in-footprint merged rectangle, split unanchored by any step. Identity: probable — point-in-footprint and house-plus-service-wing form fit Photos pp.3,5, but no name evidence. Prior largest discrepancy materially addressed, no regression; passes exactly at the bar.
