---
nrhp_ref: '80000935'
name: Logan House
state: delaware
county: new_castle
city: Wilmington
address: 1701 Delaware Ave.
gers_id: a421b1cb-1a5c-4ed9-8c29-afce80e5011b
overture_version: 2
status: finished
lon: -75.56238204
lat: 39.758301440000004
eave_height_m: 10.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000935.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000935.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000935
anchor:
  lon: -75.56238204
  lat: 39.758301440000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000e8eb432800e452c08d0dddec0fe14340d13c8045fee352c041c4bc7d0ce1434043e7902ffce352c07beaa2320fe143405b0c1ea6fde352c02656a1dc11e1434025f6bf12fee352c0c733c3a112e14340e8eb432800e452c08d0dddec0fe14340
  bbox:
  - -75.5625096
  - 39.7581937
  - -75.5622672
  - 39.7583811
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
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

# 80000935 — Logan House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos eastern elevation viewed. Quoted: 'northwest corner of the intersection of Delaware Avenue and du Pont Street'; 'square building is built of brick laid in a common bond. A flat roof with a boxed cornice and a plain frieze surmounts the tall three-story structure'; 'Three one-story wings extend from the northern elevation'; 'facade and the eastern elevation are five-bays wide' with 'four-over-six windows on the second story, and four-over-four windows on the third'; centre facade entrance, barber-shop door left, corner tavern entrance 'flanked by fluted pilasters', du Pont Street double doors; carriage house NE NOT modelled (separate).

Identity confidence: confident. Chosen GERS a421b1cb-1a5c-4ed9-8c29-afce80e5011b v2,
score 18.3, dist 80.6 m, area 218.7 m2,
Overture height 8.078540802001953, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Kelly's Logan House",
evidence ["name-sim 0.73 'Kelly's Logan House'"]. NRHP point [-75.56161395699996, 39.75775648500007] (never the anchor).
Match decision: REASSIGNED: top candidate 2936e642 (score 90.0, point-in-footprint) REJECTED - 1,916 m2 unnamed retail footprint SE across Delaware Ave (Trolley Square retail), not a square 3-storey house. Chosen candidate a421b1cb 'Kelly's Logan House' (score 18.3, dist 80.6 m from the misplaced NRHP point, area 218.7 m2, height 8.08 m): exact surviving name/address 1701 Delaware Ave at Delaware/du Pont NW corner, square plan matching Sec.7. Identity confident on name+address+form despite low score. Footprint includes northern one-storey wings as the v3.4..6.8 strip, modelled as three wing sections.
Anchor = footprint ring vertex-mean (-75.56238204, 39.758301440000004), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

Tall 3-storey square brick Italianate hotel/tavern, flat roof boxed cornice, 5x5 bays, three 1-storey north wings, corner + centre + du Pont entrances.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/dormers/porches as documented; lettering not modelled.

Heights: eave 10.5 m, total 11.0 m. Eave 10.5 m, parapet/cornice 11.0 m from tall three-storey text + eastern-elevation photo; Overture height 8.08 m below eave, not used.
Uncertainties: unseen elevations follow the documented bay rhythm;
footprint_problem=merged — merged/oversize footprint portions are
modelled as lower inferred wings/extensions and flagged, not asserted as
nomination fabric. Status held pending independent judge.

## Judge reviews

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: The documented "square" main block is modelled rectangular (14.2x11.9 m), and the three north wings form one undifferentiated full-width brick strip (clapboard c.1910 and concrete-block c.1960 wings not distinguished).
footprintProblem: merged

Independent critical judge NJ14 (did not sculpt). Order: massing/roof, openings/bays, features, materials/color, footprint fit. Renderer beige walls not penalised; materials judged from palette/baseColor/texture in sculpt.py (brick WALL [0.52,0.32,0.26], TEXTURE=brick, flat roof [0.36,0.36,0.38]).

Justification: Borderline pass. Tall three-storey flat-roofed brick block (eave 10.5 m) with boxed-cornice/frieze band, floor string bands, regular five-bay upper fenestration on facade and eastern elevation, centre + barber-shop + corner tavern + du Pont Street entrances, corner column/canopy and three one-storey north wings — recognisably the Sec.7/eastern-elevation-photo building. Weaknesses: rectangular not square plan, wing materials undifferentiated, fluted pilasters at the corner entrance absent, east ground floor lacks its windows, and west/north five-bay regularity is inferred. No opening-regularity regression.

Identity: Reassigned and confident — top candidate (1,916 m2 unnamed retail footprint across Delaware Ave) correctly rejected; chosen "Kelly's Logan House" footprint matches surviving name, 1701 Delaware Ave at the Delaware/du Pont NW corner, and square-ish three-storey form despite the 80.6 m offset from the misplaced NRHP point. Carriage house correctly not modelled.
