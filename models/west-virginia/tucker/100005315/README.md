---
nrhp_ref: '100005315'
name: National Bank of Davis
state: west-virginia
county: tucker
city: Davis
address: 417 William Ave.
gers_id: 635873f2-161c-4de3-aa70-4816215347d5
overture_version: 2
status: finished
held_reason: null
lon: -79.46508956
lat: 39.12859181
eave_height_m: 10.2
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005315.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005315.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005315
anchor:
  lon: -79.46508956
  lat: 39.12859181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f6e34059c2dd53c018c627ae74904340d8b38c79c2dd53c0e222f77475904340a344a6d7c1dd53c07c43e1b375904340430bbf8ac2dd53c080da03087a9043408a100d41c4dd53c0e62fe35c7990434082ffad64c7dd53c00a0cfe2378904340ee146179c6dd53c0e961687572904340c556d0b4c4dd53c0018a912573904340d7aab8ccc4dd53c0e9ff0bba73904340c6b82c70c3dd53c0183cf14174904340f6e34059c2dd53c018c627ae74904340
  bbox:
  - -79.465295
  - 39.128493
  - -79.4649562
  - 39.1287241
publishable: true
footprint_problem: assumptive
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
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

# 100005315 — National Bank of Davis

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

NOT DIGITIZED at NPS (Text+Photos 1965-byte placeholders). Substitute evidence (Wikipedia summary of nomination, accessed 2026-12-31): 1892+1915 nine-bay Richardsonian Romanesque, random ashlar sandstone, bracketed eaves decorative frieze hipped roof, double-hung wood windows half-round arches 1st+3rd stories, stone sills/headers, hipped sections connected side-gabled hyphen, copper-painted standing-seam metal roof on prominent wooden brackets, William Ave storefront metal sign panel (lettering not modelled). Label substitute-source, not photo-reviewed.

## Match decision

Top score 77.9 dist 10.3 m name 'The Nation Bank of Davis Building', 477.9 m2, 26.4x19.8 m frame, polygon-overlap. Accepted on name+size; evidence substitute.
Anchor = footprint ring vertex-mean (-79.46508956, 39.12859181),
never the NRHP point [-79.46488492877744, 39.128674784929274]. Footprint 477.9 m2,
dist 10.3 m, score 77.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'The Nation Bank of Davis Building'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.2 m, total 13.4 m. Eave 10.2/total 13.4 from 3 stories+hip; Overture height 7.12 not used as total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge (did not sculpt). Held, publishable false, until judged.

## Stage-5 fix (held pending re-judge)

Floating facade fixed: nine-bay front split by wall plane - section bays on v=8.0, centre hyphen bays and door on actual recessed hyphen wall v=6.5; frieze/belt bands, brackets and metal sign panel broken at the recess and placed on each section/hyphen plane. Unevidenced chimney removed. William Ave storefront distinguished with stone header/sill trim at ground section bays under sign panels. Side/rear bay grids labelled inference in code (substitute evidence only, not photo-reviewed). Model depth extended to 16.5 m toward 19.8 m footprint frame, still assumptive; roof colour desaturated.

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-5.gltf` == `candidate.gltf`, rebuild verified no-arg.

## Stage-6 fix (held pending re-judge)

Depth re-rooted to the footprint frame: the footprint polygon in the model uv frame spans v=-7.48..12.29 (19.8 m), so both hipped sections now run v=-7.5..12.3 (19.8 m modelled depth, was 16.5 m at v=-8.5..8 and offset from the polygon). Hyphen keeps its 1.5 m front recess (v=10.8) and 1.5 m rear inset (v=-6.0). All facade elements moved with their wall planes: nine-bay section windows/storefront trim/sign panels/frieze+belt bands/brackets on v=12.3, hyphen bays/door/sign/bands/brackets on the recessed v=10.8 plane, side/rear inferred grids on the new side/rear planes. No features invented; evidence remains substitute-only (NPS not digitized, not photo-reviewed) and rectangular sections still approximate the polygon's stepped rear notch and 26.4 m width (modelled 24 m).

Verdict remains HELD pending independent re-judge; not re-judged by fix agent. `rounds/stage-6.gltf` == `candidate.gltf`, rebuild verified no-arg.
