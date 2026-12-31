---
nrhp_ref: '86003755'
name: F. W. Woolworth Company Building
state: delaware
county: new_castle
city: Wilmington
address: 839 N. Market St.
gers_id: 04070e25-f3ff-4cc3-99fe-520189bbe941
overture_version: 1
status: finished
lon: -75.548812325
lat: 39.7446288
eave_height_m: 11.5
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003755
anchor:
  lon: -75.548812325
  lat: 39.7446288
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d781188d21e352c0574c5b1256df434088adeaf623e352c0d871b2c34edf4340dff137eb1de352c0d45059034adf43400a63b0871be352c0c542082351df4340d781188d21e352c0574c5b1256df4340
  bbox:
  - -75.5490701
  - 39.7444462
  - -75.5485553
  - 39.7448142
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003755 — F. W. Woolworth Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1939-40 Art Deco/Moderne three-story (third added 1959) steel-frame masonry store, square plan: black granite base, large display windows, two recessed Market St doorways, canvas awning, wide orange terracotta name band, second floor recessed peach tile with stylized lotus relief over metal casements and cream tile pylons, flat roof with central and flanking setback parapets, rear three-story tan brick wing, bricked Ninth St entrance with black granite surrounds and fluted metal lintel, 2/2 third-floor windows (Text Sec.7; Photo 21 corner view). Lettering not modelled.

MATCH: Top candidate chosen: exact name 'F.W. Woolworth Building', score 46.9, 10.4m, 983.6m2 matching 117.5x91ft parcel; identity confident. Anchor unverified.

Chosen GERS 04070e25-f3ff-4cc3-99fe-520189bbe941 v1, score 46.9, dist 10.4 m, area 983.6 m2, Overture height None, name 'F.W. Woolworth Building', evidence ['dist 10.4m', "name-sim 0.69 'F.W. Woolworth Building'"]. NRHP point [-75.54843464699997, 39.74466479300003] (never the anchor). Anchor = footprint ring vertex-mean (-75.548812325, 39.7446288), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 11.5 m, total 13.0 m. Eave/parapet 11.5-13.0m from three-story Photo 21 proportions; no Overture height.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Status held pending independent judge.

## Stage 5 fix (fixer NF32, judge NJ29 HELD 3.7, materials 2.5)
Largest discrepancy (orange terracotta name band rendered near-black): palette
reallocated within the 4-material limit — accent is now orange terracotta
[0.85,0.42,0.18] used ONLY by the name band (12 tris in candidate); all glazing
and glass doors moved to the dark roof material [0.20,0.20,0.23], which also
carries the black granite base and roof caps. Related: canvas awning roof ->
trim (cream); 1959 third story wall -> trim for its lighter brick. Rear tan-brick
wing and lotus relief remain unmodelled (palette limit). Materials verified in
candidate.gltf; render checked (band on far Market St facade in isometric view).
`rounds/stage-5.gltf` byte-equal to `candidate.gltf` (cmp verified).

## Judge reviews

# Judge review — 86003755 (separate critical judge NJ29, did not sculpt)

Final scores: 4.0/4.0/3.5/2.5/4.5 = 3.7
Verdict: HELD
Largest discrepancy: The signature wide orange terracotta name band is rendered in the near-black accent (shared with the granite base), so the Market St facade's main color break reads black, not orange.
footprintProblem: none

Identity: confident. Exact-name footprint, 983.6 m2 against the documented 117.5 x 91 ft parcel, 10.4 m from the NRHP point; Photo 21 corner view matches the square plan.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): flat-roofed square massing, stepped central/flanking parapets, set-back 1959 third story, regular display-window/casement/third-floor rhythms, cream pylons, canvas awning and granite base are convincing, with no opening regressions. Held on materials alone (category below 3 despite the mean): peach-tan stucco-textured walls cover every elevation including the tan brick rear wing and lighter third-story brick, the lotus relief is absent, and the palette spends its one accent on both black granite and the orange terracotta band, losing the building's defining orange/peach/cream scheme. Footprint fit is excellent.

## Re-judge (independent re-judge NR25, did not sculpt/fix; stage-5 candidate cmp-verified byte-identical to rounds/stage-5.gltf)

Re-judge scores: 4.0/4.0/3.5/3.5/4.5 = 3.9
Verdict: PASS
Largest discrepancy: Rear tan-brick wing and lotus relief remain unmodelled — peach stucco-textured wall still covers every elevation, and the 1959 third story reads cream trim rather than lighter brick.
footprintProblem: none

Identity: confident — exact-name footprint 'F.W. Woolworth Building', 983.6 m2 against the documented 117.5 x 91 ft parcel, 10.4 m from the NRHP point; Photo 21 corner view matches the square plan.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Flat-roofed square massing, stepped central/flanking parapets and set-back third story are convincing; display-window, casement and third-floor rhythms are regular with no opening regressions. Cream pylons, canvas awning, granite base and name band are present; recessed doorways, bricked Ninth St entrance with fluted lintel and lotus relief are absent, capping features. Materials scored from sculpt.py palette, not the beige flat render: stage-5 reallocation fixes the prior failure — orange terracotta accent [0.85,0.42,0.18] is now used only by the name band, dark roof material [0.20,0.20,0.23] carries glazing and black granite base, peach wall [0.82,0.62,0.50] with cream trim pylons/awning restores the defining orange/peach/cream scheme, subject to the rear-wing/third-story caveat above. Footprint fit excellent; no regression vs prior JUDGE.md.
