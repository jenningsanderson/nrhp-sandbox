---
nrhp_ref: '85000310'
name: Talley, William, House
state: delaware
county: new_castle
city: Wilmington
address: 1813 Foulk Rd.
gers_id: 271d1e8f-6404-449d-ac7f-aa17537cc5c1
overture_version: 2
status: finished
lon: -75.51530234166667
lat: 39.80980505
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000310
anchor:
  lon: -75.51530234166667
  lat: 39.80980505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005c5da9c2fae052c049772167abe743400240ba7dfbe052c0d30440cba9e74340eb8abe27fbe052c09df17d71a9e74340fc4e3860fce052c0c25d0718a7e74340eb8abe27fbe052c01cc3adcca5e74340507e41c1fbe052c053ae9575a4e743406839758afae052c00012972da3e743406f89b729f9e052c06974626aa6e743409833db15fae052c03904334ba7e743400906c6b0f9e052c033e59e09a8e74340807b4386fae052c003756feaa8e74340a40fa7ddf9e052c0972e0e78aae743405c5da9c2fae052c049772167abe74340
  bbox:
  - -75.5154038
  - 39.8096673
  - -75.5152077
  - 39.8099183
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000310 — Talley, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

"two and a half stories high, and cedar shingles cover its steep pitch gable roof. Two rectangular inside end brick chimneys"; "facade is four bays wide with four windows on the second floor. The two central bays on the first floor contain doors"; "only windows in the north and south ends ... are two small ones in each gable peak. A shed roof addition ... extends at the north end"; well house "one story rectangular building covered with German siding" (Sec.7). Photos 1-5 viewed; barn Photo 6 not modelled.

Identity confidence: confident — exact Overture name + stepped plan vs Photos; top MRI candidate rejected by name/use/size. Chosen GERS 271d1e8f-6404-449d-ac7f-aa17537cc5c1 v2,
score 16.2, dist 48.7 m, area 219.9 m2,
Overture height 4.920480251312256, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'William Talley House',
evidence ["name-sim 0.65 'William Talley House'"]. Top candidate was 26d2d826-1226-40d5-84b8-1ed5905c4f52 score 37.5,
dist 2.5 m, area 1144.3 m2, name 'Delaware MRI and CT'.
NRHP point [-75.51541899099993, 39.80923859500007] (never the anchor).
Anchor = footprint ring vertex-mean (-75.51530234166667, 39.80980505), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: Stone main block (u-12.2..0.7, v-9..-1.6) + rear/north addition + well house filling stepped footprint; porch/dormer/chimneys.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 5.6 m, total 8.8 m. 2.5-story stone main block eave 5.6/ridge 8.8 m from Photos 1,2,5 proportions; Overture height 4.92 m below ridge.
Uncertainties: Addition/well-house split inferred from stepped footprint + Photos 3-4; dormer modelled gabled not shed; shutters not modelled; anchor unverified.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

Final scores: 3.5/4.0/3.5/3.0/3.5 = 3.5
Verdict: PASS
Largest discrepancy: North addition and well house share the main block's stone palette/texture and the addition gets a full gable instead of its shed-roof/shake-and-stucco form.
footprintProblem: none

Separate critical judge NJ27; did not sculpt. Rendered candidate.gltf with pipeline/render_gltf_png.py to judge-scratch-NJ27 and compared with cache-NC27 Photos 1-5 and Section 7.
Justification: Massing/roof 3.5 — 2.5-story steep-gabled stone main block, lower rear/north addition and 1-story well house fill the stepped plan, though addition roof form is simplified. Openings/bays 4.0 — four-bay facade, two central first-floor doors under shed porch on posts, four upper windows and two small gable-peak windows per end are regular and documented; shutters omitted. Features 3.5 — inside-end chimneys, porch and steps present; large addition dormer is gabled not shed. Materials/color 3.0 — palette WALL stone brown-grey [0.42,0.36,0.30] with cedar-brown roof suits fieldstone, but stucco/shake addition and German-sided well house are not differentiated. Footprint fit 3.5 — blocks follow the stepped named footprint; addition/well-house split is inferred.
Identity: confident — Overture name 'William Talley House', stepped main+addition+well-house plan matches Photos 1-4; the nearer Delaware MRI and CT candidate was rightly rejected by name/use/size. No regularity/regression or silhouette-detail error beyond the dormer/addition simplifications above.
