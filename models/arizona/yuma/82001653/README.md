---
nrhp_ref: '82001653'
name: Power Apartments
state: arizona
county: yuma
city: Yuma
address: 20 W. 3rd St.
gers_id: 387f9060-c7f2-48d3-893e-d217ea24f62a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.61978061
lat: 32.72290441
eave_height_m: 6.7
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001653.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001653.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001653
sculpt: sculpt.py
anchor:
  lon: -114.61978061
  lat: 32.72290441
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000381504eaa8a75cc006afa7678b5c4040cc3b985eaca75cc02afb534f8b5c40401f23ea4faca75cc0cb54771b8a5c4040a8514832aba75cc0f5d3241d8a5c40407fd29a30aba75cc0d399208f855c40402b025251aba75cc098dd9387855c404049490f43aba75cc06374e558835c404098ef2ab5a8a75cc028b85851835c4040e5d18db0a8a75cc084bc1e4c8a5c404086f766e5a8a75cc0543882548a5c4040381504eaa8a75cc006afa7678b5c4040
  bbox:
  - -114.6198956
  - 32.7227575
  - -114.619671
  - 32.7230043
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001653 — Power Apartments

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

1915 two-story double-brick Spanish Colonial Revival apartments, rectangular about 60ft wide x 20ft deep x 22ft high, bracketed cornice with red-tiled upper surface, segmental entry hood with returns on pilasters and pair of columns, window recess with bracketed wrought-iron railing above entry, flat and round-topped front windows, block addition on east side. Photo: south and west facades, tall chimney. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `387f9060-c7f2-48d3-893e-d217ea24f62a` v2, score 15.5, dist 24.5 m,
area 413.6 m², height 5.53269624710083, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
identity_held: nearest footprint 21x27m/414m2 is merged with rear/east additions vs documented 60x20ft block; modelled documented front block at footprint south edge plus east addition, openings on modelled walls only.
Anchor = footprint ring vertex-mean (-114.61978061, 32.72290441), never the NRHP point [-114.61971687199997, 32.72253620200007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.0×27.3 m frame (u at 179.7°, front S at +v);
   modelled main mass u -9.0..9.6, v 8.6..15.9 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Front block resized to documented 60x20 ft (18.29x6.10 m) at footprint front edge, east addition attached to its rear; saturated red flat roof muted (tile kept to cornice cap). Merged-footprint identity remains held.

Heights eave 6.7 m / total 7.1 m from nomination dimensions, story count and
photo proportion. Palette wall [0.62, 0.44, 0.36, 1], roof [0.6, 0.3, 0.22, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001653 Power Apartments

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/4/4/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Chosen footprint is merged (21x27 m/414 m2, score 15.5, 24.5 m away) vs documented 60x20 ft block; identity_held
footprintProblem: merged

## Critique
Modelled front block itself is good: two stories, flat/round-topped front windows, segmental entry hood on columns, railing above entry, bracketed cornice with red-tile cap, east addition and tall chimney. Saturated red flat roof overstates tile (tile is cornice surface only).

## Regression / detail check
Front bay rhythm regular, arched ground vs flat upper windows correct; chimney is documented. Footprint fit fails pass bar due merged footprint.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: chosen footprint is merged (414 m2, score 15.5, 24.5 m away) vs documented 60x20 ft block; identity_held
footprintProblem: merged

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Front block resized to documented 60x20 ft with east addition, entry hood/columns, railing, bracketed cornice with tile cap, round-topped windows and chimney; saturated red roof muted to cornice tile only. Model good, footprint identity caps score.

Regression/detail check: Vs stage-3: size/roof-colour corrections; chimney rooted, openings regular, no signage.
