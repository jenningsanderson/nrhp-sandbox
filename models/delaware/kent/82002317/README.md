---
nrhp_ref: '82002317'
name: Elizabeth Stubbs House
state: delaware
county: kent
city: Little Creek
address: Main St.
gers_id: 135283b9-2d81-4675-a410-c51f9f6e911d
overture_version: 4
status: held
lon: -75.44708090909091
lat: 39.16331284545454
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002317.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002317.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002317
anchor:
  lon: -75.44708090909091
  lat: 39.16331284545454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000502047ce9ddc52c071395e81e8944340808ddab39ddc52c0ad3da2f8e79443401a660d839edc52c0fbacd799e79443404489963c9edc52c02b65be28e6944340330a383a9ddc52c025ea059fe6944340b65e1d119ddc52c025d698c6e59443401525d7039cdc52c09cd8e841e694434033b1af2b9cdc52c06030c912e794434075d487e49adc52c0dd651aa8e7944340b10342469bdc52c0ac657ca9e9944340502047ce9ddc52c071395e81e8944340
  bbox:
  - -75.4471748
  - 39.1632622
  - -75.4469539
  - 39.1633808
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e7e658e8-bd0f-4c4a-8cd9-0114e031b611
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002317 — Elizabeth Stubbs House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text: "two-story frame and weatherboard dwelling, 25 feet by 44 feet including the rear wings... grey slate, concave, mansard roof with gable dormers... over-sized dentil moldings... patterned square and hexagonal slate roof tiles... full facade porch that wraps around the south side... square column supports... one-story lean-to to the extreme rear... three-bay, side-hall-plan." Photos: front with 2 facade dormers + wraparound porch, side/rear wing.
No Mapillary used; NPS text/photos sufficient (cache-K6).

## Match decision

Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 137.5 m2. Identity confident; 18-degree frame splits front mansard block / rear wings / lean-to as described. Porch included in outline east/south.
NRHP point [-75.44703072299995, 39.163345969000034] (never the anchor). Anchor = footprint ring
vertex-mean (-75.4470809, 39.1633128), unverified.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/dormers per Section 7 and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/porch/chimneys as documented.

Form: White weatherboard Second Empire front block, slate mansard + dormers, wraparound porch, rear gabled wings + lean-to.
Heights: eave 6.0 m, total 9.6 m. Front eave 6.0 m, mansard top 9.6 m from Photos (2-story + mansard dormers); no Overture height.
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Mansard concavity approximated by steep hip+flat top; north openings inferred; porch floor was removed in 1980 photo, modelled intact per text; anchor unverified.

5. Stage-5 fix (judge KJ8, 3.3 HELD): concave slate mansard rebuilt as a tiered profile (steep at the eave, easing to a centred flat top) replacing the steep hip + offset flat-top box; facade and side dormers moved flush with the mansard eaves (side dormer no longer malformed/buried); rear gable wing lowered and narrowed (eave 5.2m, shallow ridge 6.9m) so it no longer dominates the front block, lean-to narrowed with it; segmented porch shed roofs replaced by one continuous near-flat wraparound porch roof on thicker columns; wall/roof palette lightened/darkened toward white weatherboard and dark slate. Render checked against stage 3 and the front/side photos; openings remain regular. Awaiting re-judge.

## Judge reviews

Final scores: 3.0/3.5/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Concave slate mansard rendered as steep hip with offset flat-top box and malformed side dormer; rear gable wing dominates front block.
footprintProblem: none

Judge KJ8, separate critical judge, did not sculpt. Rendered candidate.gltf and compared with cache-K6 nomination text/photos.
Identity: confident (point-in-footprint, score 90, 25x44ft incl. rear wings, porch in outline).
Massing/roof 3.0: front block/rear wings/lean-to present but mansard form and rear-wing scale wrong vs photos. Openings 3.5: 3-bay side-hall facade correct, side openings plausible/inferred. Features 3.0: wraparound porch, square columns, dentil band and dormers present, but porch roofs segmented, columns thin/dark, dormer geometry malformed, no scroll/patterned slate. Materials 3.5: white weatherboard and dark slate broadly right, render tan. Footprint 3.5: outline supports split, anchor unverified.

## Re-judge stage 5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.5/3.5 = 3.4
Verdict: HELD
Largest discrepancy: Dormers still read as buried fragments sliced by the mansard slope, not the large flush gable dormers in the photos.
footprintProblem: none
Justification: Candidate == rounds/stage-5.gltf (md5 verified), rendered and compared with cache-K6 text/photos. Stage-5 fix partly addressed the prior largest discrepancy: tiered profile now reads concave slate mansard with centred flat top, rear gable wing lowered/narrowed, and one continuous wraparound porch roof on thicker columns replaces segmented sheds — massing/roof 3.5. But dormer fronts sit behind the mansard eave/slope and render as small triangular fragments on facade and south side vs prominent gable dormers with scroll trim in photos; no patterned slate — features 3.0. Openings 3.0: regular 3-bay side-hall facade, but front-block side walls are blank where photos show side windows, north inferred. Materials 3.5 white weatherboard/dark slate (render tan). Footprint 3.5: point-in-footprint outline supports front block/rear wings/lean-to/porch, anchor unverified. Regression: bay rhythm regular, no complexity without evidence; silhouette dormer defect remains. Identity: confident (point-in-footprint, score 90, 25x44ft incl. rear wings).
