---
nrhp_ref: '85000156'
name: Schagrin, Charles, Building
state: delaware
county: new_castle
city: Wilmington
address: 608 N. Market St.
gers_id: f4cddbbe-fbc6-4653-bfb1-18d5c51ae858
overture_version: 2
status: finished
lon: -75.5498195
lat: 39.742138975
eave_height_m: 11.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000156
anchor:
  lon: -75.5498195
  lat: 39.742138975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000004b5ceae31e352c099b8551003df4340c865378e33e352c055f0259efdde4340fae472cd2ee352c0df9d21c1f9de434036340aee2ce352c0b9252834ffde434004b5ceae31e352c099b8551003df4340
  bbox:
  - -75.5500217
  - 39.7419969
  - -75.5496173
  - 39.742281
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000156 — Schagrin, Charles, Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 byte-equal to candidate (`cmp` verified), pending judge. Status held.

## Evidence (Section 7, quoted)

"A three-story, single-bay commercial building... rectangular plan constructed of Flemish bond brick with mock glazed headers. The storefront is a recessed display window with an aluminum frame. Vertical black granite strips decorate both sides... A stuccoed sign framed by horizontal copper bands runs between the first and second story. A large single-light central window is found on the second and third floors with a stepped concrete window frame. Vertical bands of downward pointing chevrons flank the central window. A pressed metal cornice supported by two large modillions and concrete wall caps in the shape of battlements hide the buildings flat roof." Lot: "Beginning at a point on Market Street 83' from the southeast corner of East Sixth Street and North Market Street; thence easterly... 110.5'; thence northerly... 21'".

Schagrin, Charles, Building (608 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (Schagrin LEFT, Louis McLane House 606 RIGHT). Early-19th-c. three-story single-bay Flemish-bond brick (mock glazed headers), 1918 facade, 1948 Art Deco remodel: recessed aluminium-frame display storefront, vertical black granite strips to 2nd-floor sill, stucco sign between copper bands, large single-light central window floors 2-3 in stepped concrete frame flanked by downward-chevron bands, pressed-metal cornice on two large modillions + battlement-shaped concrete wall caps hiding flat roof.
MATCH DECISION (merged footprint): top candidate f4cddbbe (score 35.9, dist 4.1 m, 590.6 m2, h 12.51) is the east-side Market frontage block merging 606 McLane (south) + 608 Schagrin (north) - frontage 20.9 m, depth 28.0 m. Schagrin lot is 21 ft (6.4 m) wide x 110.5 ft deep beginning 83 ft from SE corner E.6th/Market, extending easterly; photo shows Schagrin as the narrow northern unit beside wider McLane. Model ONLY the northern 6.4 m strip (u -10.4..-4.0) of the merged footprint; southern remainder is McLane, not modelled. East-side rear footprint e8fbad8f (King St side) and west-side c2ee78ee rejected. Frame u N->S along frontage (242 deg), v east into building; facade v=-14.0. Anchor = merged footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above.

Identity confidence: probable-confident (merged footprint, northern strip modelled). Chosen GERS f4cddbbe-fbc6-4653-bfb1-18d5c51ae858 v2,
score 35.9, dist 4.1 m, area 590.6 m2,
Overture height 12.508137702941895, name None, evidence ['dist 4.1m'].
NRHP point [-75.54958178299995, 39.74213645900005] (never the anchor).
Anchor = footprint ring vertex-mean (-75.5498195, 39.742138975), unverified.
No Mapillary used; NPS photos sufficient. Render checked vs nomination photo(s).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/canopy/bay/chimneys/dormers as documented; lettering not modelled.

Heights: eave 11.4 m, total 12.0 m. 3-story single-bay; eave 11.4/battlement caps 12.0 m from Photo p.1 vs McLane neighbour; merged-footprint Overture height 12.51 m corroborates.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Merged footprint: strip boundary at 6.4 m from north edge inferred from 21 ft lot + photo proportions vs McLane; building depth modelled full 28 m footprint depth (lot 33.7 m); rear openings inferred; chevrons approximated as stacked blocks; anchor is merged-footprint mean, unverified.

## Judge reviews

# Judge NJ36 (independent; did not sculpt) — 85000156 Schagrin, Charles, Building

Final scores: 3.5/4.0/4.0/3.5/3.0 = 3.60
Verdict: PASS
Largest discrepancy: Merged footprint truncates the depth to 28.0 m against the documented 110.5 ft (33.7 m) lot, so the rear of the building is short.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Massing is the documented 3-story single-bay flat-roof block, modelled only as the northern 6.4 m strip of the merged 606/608 footprint (frame check: negative u is the northern end), height plausible against the McLane neighbour in Photo p.1 and the merged Overture height. Openings match: recessed display storefront with side door and large single-light central windows on floors 2-3. Features are the identity of this facade and are present: black granite strips to the 2nd-floor sill, stucco sign between bands, stacked-block chevron bands (read as blocks, not true downward chevrons), stepped concrete window frame, pressed-metal cornice on two modillions, battlement-shaped wall caps. Materials scored from sculpt.py/glTF palette, not the flat render: brick texture, wall [0.45,0.30,0.24] suits dark Flemish-bond brick, cream trim suits concrete, dark accent suits granite; the copper sign bands are dark rather than copper. Footprint fit is only adequate because of the merged footprint and truncated depth, though frontage and strip position are right.
Identity: probable-confident — merged footprint with the northern strip modelled; lot width (21 ft) and photo relationship to the wider McLane House support the split, but the boundary is inferred.
