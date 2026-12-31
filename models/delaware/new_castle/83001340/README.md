---
nrhp_ref: '83001340'
name: Stewart, James, Jr., House
state: delaware
county: new_castle
city: Christina
address: Whitten Rd.
gers_id: c0bd2289-ca33-48b0-a2b7-46747d608dac
overture_version: 2
status: finished
lon: -75.68330831
lat: 39.64062
eave_height_m: 7.0
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001340.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001340.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001340
anchor:
  lon: -75.68330831
  lat: 39.64062
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000006afc1de5bbeb52c070dd83c602d24340dadc3de5bdeb52c053b6a39300d243406a6f4b3fbceb52c0ba731717fdd14340c4753172bbeb52c09008d7edfdd1434035481c0dbbeb52c06170cd1dfdd14340c57b69e5b9eb52c0368fc360fed14340e896676fbaeb52c089fdaf84ffd14340b33e8adfb9eb52c00c66023400d24340e837a7edbaeb52c09f6120be02d243407cc6cf90bbeb52c076fc170802d243406afc1de5bbeb52c070dd83c602d24340
  bbox:
  - -75.6834653
  - 39.6405362
  - -75.6832198
  - 39.6407097
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 4.0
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

# 83001340 — Stewart, James, Jr., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held (not yet independently judged). No Mapillary used; NPS
nomination text/photos sufficient.

## Match decision

Top candidate chosen: exact name "James Stewart, Jr. House", point-in-footprint, score 108.2, dist 0.0 m, area 253.7 m2. Identity confident.
Chosen GERS c0bd2289-ca33-48b0-a2b7-46747d608dac v2, score 108.2, dist 0.0 m,
area 253.7 m2, Overture height 5.293457508087158, name 'James Stewart, Jr. House',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.73 'James Stewart, Jr. House'"]. NRHP point [-75.68327100499994, 39.640689268000074] (never the anchor).
Anchor = footprint ring vertex-mean (-75.68330831, 39.64062), unverified.

## Evidence

Text: "brick, five bay late eighteenth century dwelling...larger section three bays wide, double pile, two and a half stories to a gable-roofed attic with linked stuccoed interior chimney at the west end; smaller section to the east two bays, single pile, two stories, lower ridgeline, tall capped interior chimney at eastern end...Flemish bond facade...three bay, one story, hip-roofed facade porch with turned posts...raised basement, flat-arched windows...principal entrance at eastern end of double pile block, secondary entrance immediately to right". Photo p.1 facade from west viewed.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/porches/chimneys as documented; lettering not modelled.

Form modelled: Brick 5-bay facade (SE, to road): taller 2.5-story double-pile west block + lower 2-story single-pile east block, both gabled, end chimneys, 3-bay hip-roofed facade porch over the two adjacent doors, raised-basement flat-arch windows.

Heights: eave 7.0 m, total 11.0 m. West eave 7.0/ridge 10.4 m (2.5 stories over raised basement), east eave 6.2/ridge 8.8 m, from Photo p.1 proportions; Overture height 5.29 m is below eave, not used.

## Uncertainties / footprint problems

Footprint extends well north of plausible double/single-pile depths (main depth 14.7 m in footprint vs ~10.7 m modelled; east 10.3 vs 7.0 m) — likely ML merge with rear shed/trees; model inset from rear edge, porch protrusion on facade side matches footprint exactly. Anchor unverified. Rear shed in the angle not separately modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring. Rendered with
pipeline/render_gltf_png.py and viewed; obvious errors fixed before
stage-3 was finalised.

## Judge reviews

# Judge NJ21 (separate critical judge, did not sculpt) — 83001340 Stewart, James, Jr., House
Final scores: 4/3.5/3.5/4/3 = 3.6
Verdict: PASS
Largest discrepancy: Footprint depth far exceeds double/single-pile depths (main 14.7 m vs ~10.7 m modelled), likely merged with rear shed/trees; model inset from the rear edge.
footprintProblem: merged

Justification: Massing/roof 4 — taller 2.5-story double-pile west block and lower 2-story east block, both gabled with end chimneys and lower east ridgeline, as documented/photographed; east facade recess is stronger than the text's "unified continuous facade". Openings/bays 3.5 — regular 5-bay upper facade, adjacent principal/secondary doors under the porch, raised-basement flat arches, west attic window; basement arches run on the west facade line across the recessed east block. Features 3.5 — 3-bay hip-roofed facade porch present but turned posts are plain columns with an undocumented rail; linked/belt-course chimney detail simplified. Materials/color 4 — brick palette WALL [0.5,0.29,0.23] brick texture (avg RGB 121,71,56; beige flat render is the renderer's no-baseColorFactor default). Footprint fit 3 — porch protrusion matches footprint, rear inset, anchor unverified.
Identity: Confident — exact-name footprint, NRHP point inside it, two-section form matches photo.
