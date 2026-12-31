---
nrhp_ref: '82001647'
name: Mexican Consulate
state: arizona
county: yuma
city: Yuma
address: 129 W. 4th St.
gers_id: 80f63943-dc86-433c-a9b7-43c5ca18e08f
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.62132617
lat: 32.71948787
eave_height_m: 3.2
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001647.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001647.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001647
sculpt: sculpt.py
anchor:
  lon: -114.62132617
  lat: 32.71948787
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bf0cc688c4a75cc0c343bd851a5c4040f5ac5a88c4a75cc02458665b175c40409c1fda22c4a75cc02458665b175c40409c1fda22c4a75cc0b931e2a7165c40404350dac0c2a75cc0b931e2a7165c40400db045c1c2a75cc0c343bd851a5c4040bf0cc688c4a75cc0c343bd851a5c4040
  bbox:
  - -114.6213705
  - 32.7194414
  - -114.6212618
  - 32.7195594
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001647 — Mexican Consulate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge verdict HELD; see JUDGE.md).

## Evidence

c.1892 one-story adobe/brick cottage 35x32ft, rectangular plan, gabled roof main axis parallel to street with central gable on front plane, shingled roofs, L-shaped wood-frame porch, tall narrow discrete openings, simple detailing except porch fascia. Photo: north and western facades. Nomination Text and Photos PDFs fetched to tranche cache-az2-3 and read/viewed (photo contact sheet). Mapillary not used.

## Match decision

Chosen GERS `80f63943-dc86-433c-a9b7-43c5ca18e08f` v1, score 26.5, dist 13.5 m,
area 127.3 m², height None, sources ['OpenStreetMap'], name None.
identity_held: reassigned from nearest c8478519 (12x20m, east, consistent with 115 W.4th) to 80f63943 (10x13m, west) by address order (129 west of 115) and 35x32ft size convergence; assumptive.
Anchor = footprint ring vertex-mean (-114.62132617, 32.71948787), never the NRHP point [-114.62123366999998, 32.71967957100003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.2×13.1 m frame (u at 0.0°, front N at +v);
   modelled main mass u -3.9..5.8, v -2.8..7.6 — openings placed on modelled
   walls, not the footprint bounding box, where the footprint is merged/oversize.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: bands/cornices, porch/arcade/loggia, chimneys, parapets as documented; lettering not modelled.
5. Stage-5 fix (judge largest discrepancy): Plan axes un-swapped to documented ~35 ft front x 32 ft deep (10.2x9.75 m modelled); central front gable enlarged and L-porch given decks, fascia boards and outer-edge columns on both legs so the wrap reads.

Heights eave 3.2 m / total 5.0 m from nomination dimensions, story count and
photo proportion. Palette wall [0.78, 0.68, 0.55, 1], roof [0.45, 0.38, 0.32, 1], texture stucco.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.

## Judge reviews

# Judge review — 82001647 Mexican Consulate

Independent judge (not sculptor). Evidence: nomination Text/Photos from cache-az2-3
(Section 7/inventory description + photo), README match decision, candidate.gltf
render via pipeline/render_gltf_png.py, sculpt.py inspected only to confirm
features on the far side of the fixed isometric render. No sculpt.py edits.
Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: L-shaped porch and central front gable read weakly in render; modelled plan axes are effectively swapped vs documented 35x32 ft and identity is assumptive reassignment
footprintProblem: none

## Critique
One-story gabled cottage mass, tall narrow front openings with central door, central gable, L-porch roofs/columns and fascia band are present. Roof/porch junction is muddled and porch does not wrap as clearly as photo; adobe/brick palette is plausible but generic stucco.

## Regression / detail check
Openings are regular discrete rectangles, no invented signage/chimney/dormer; central gable is a gable, not a spire/statue. Identity_held reassignment (score 26.5) caps footprint confidence.
Window/opening regularity checked against photo rhythm; silhouette details
(chimneys, dormers, signage, finials/statue-vs-spire) checked as noted above.

## Re-judge (stage-5, independent)

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: identity is assumptive reassignment and roof/porch junction still reads muddled in render
footprintProblem: none

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Plan axes un-swapped to documented 35x32 ft, central front gable enlarged, L-porch decks/fascia/columns on both legs. Tall narrow openings and adobe/brick palette plausible but generic; chosen footprint by address-order/size convergence only.

Regression/detail check: Vs stage-3: axis/porch/gable corrections, no new ornament; central gable is a gable not spire, openings regular.
