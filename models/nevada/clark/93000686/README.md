---
nrhp_ref: 93000686
name: Huntridge Theater
state: nevada
county: clark
city: Las Vegas
address: 1208 E. Charleston Blvd.
gers_id: 7c35af4c-e376-47cb-bced-2407d02078a2
overture_version: 2
status: finished
held_reason: null
lon: -115.13624607222222
lat: 36.15810881666667
eave_height_m: 8.6
total_height_m: 22.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000686
anchor:
  lon: -115.13624607222222
  lat: 36.15810881666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000003a5edca1bcc85cc04a02791b401442403a5edca1bcc85cc09bcb0d863a1442408ea4ee14bcc85cc09bcb0d863a1442408ea4ee14bcc85cc04ec46c1338144240b8f8252cbbc85cc04ec46c1338144240b8f8252cbbc85cc04d767d303a1442403d8dc580b6c85cc04d767d303a1442403d8dc580b6c85cc0b4d194f8371442408d367d2cb3c85cc0b4d194f8371442408d367d2cb3c85cc0941c0b653c1442403edbb463b4c85cc0941c0b653c1442403edbb463b4c85cc04a02791b401442407f935cb4b6c85cc04a02791b401442407f935cb4b6c85cc026ca390c41144240cca3d1d3b6c85cc0855ca96741144240f6679a0bb7c85cc0a9047a9741144240ac1ff69dbac85cc0a9047a9741144240a64819ccbac85cc04a02791b401442403a5edca1bcc85cc04a02791b40144240
  bbox:
  - -115.1365132
  - 36.1579581
  - -115.1359359
  - 36.1582517
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000686 — Huntridge Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Huntridge Theater (1944, 1208 E Charleston Blvd). NPS Text Section 7 + Photos 1-2 viewed: approximately square one-story brick/concrete, flat roof interrupted by tower above marquee, bank of glass front doors emphasized by projecting rectangular piers supporting marquee, curved wall above, 75 ft rectangular fluted tower rising above entrance surmounted by neon 'Huntridge' sign (lettering not modelled), no windows, smooth Moderne walls, rounded facade/corner, small porthole under sign.

## Match decision

ACCEPT top: score 38.1 (>=34), 1.9 m, 1235.9 m2, margin 20.9. Footprint 51.9x32.5 m includes auditorium + front block.
Anchor = footprint ring vertex-mean (-115.13624607222222, 36.15810881666667),
never the NRHP point [-115.13600278599995, 36.15794122800003]. Footprint 1235.9 m2,
dist 1.9 m, score 38.1, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 22.9 m. Auditorium eave 8.6 m (Overture height 8.37 m consistent), tower top 22.9 m = documented 75 ft.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

## Judge reviews

# Judge review — 93000686 Huntridge Theater

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: 75 ft fluted tower present but marquee, curved wall, glass door bank/piers and porthole simplified; lettering correctly not modelled.
footprintProblem: none

## Assessment
Square flat-roof brick/concrete theater, tower height 22.9 m and 1236 m2 footprint converge.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Detail marquee/piers/curved facade/glass doors and tower fluting/porthole.
