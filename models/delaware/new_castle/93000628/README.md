---
nrhp_ref: '93000628'
name: Armstrong Lodge No. 26, A. F. & A. M.
state: delaware
county: new_castle
city: Newport
address: 112--114 E. Market St., Christiana Hundred
gers_id: c53e067f-caa6-47be-bd0d-e043d84920f1
overture_version: 2
status: finished
lon: -75.60775435000001
lat: 39.713620739999996
eave_height_m: 7.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000628.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000628.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000628
anchor:
  lon: -75.60775435000001
  lat: 39.713620739999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c141d6aee4e652c005ed1f555edb43404ef04dd3e7e652c04d2954dc5ddb4340a1a98da0e7e652c08ac33ea65adb4340ddc4da29e7e652c090f63fc05adb43402b4eb516e6e652c07f2ce9cd4ddb4340037cb779e3e652c06da752584edb43406253420be4e652c0ec53e98255db434079f1344fe4e652c08718af7955db4340bb53f0cae4e652c0783ea8305bdb4340cd1da276e4e652c04eed0c535bdb4340c141d6aee4e652c005ed1f555edb4340
  bbox:
  - -75.6078995
  - 39.7133119
  - -75.607634
  - 39.7138163
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000628 — Armstrong Lodge No. 26, A. F. & A. M.

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Newport Masonic Hall 1913, Colonial Revival: 'rectangular main block is five bays wide, three bays deep, and two stories high', principal facade north on sidewalk, 'long, one-story rectangular wing projects from the rear' (T-plan), dark red-to-black brick, stone foundation, central transomed double door under pedimented portico on square brick columns, display windows with pent roofs, outer commercial doors, five 1/1 second-story sash, low-pitched asphalt gable, lunette east gable/vent west, auditorium wing five bays with brick pilasters and segmental-arch openings (many bricked up), 1958 'large, arch-roofed brick addition' at south end. Photo p.1 north/west viewed, bank adjacent right.

MATCH: REASSIGNED from top candidate ed32dc58 'Newport National Bank' (score 90, point-in-footprint — NRHP point falls in the adjacent bank, which text says the lot was 'adjacent to') to candidate 2 'Newport Masonic Hall' (score 17, dist 23 m, 767 m2): exact other-name in nomination + T-plan main/wing/1958 addition footprint. Bank NOT modelled.

Identity confidence: confident — exact name + T-plan; NRHP point is in wrong (adjacent) building. Chosen GERS c53e067f-caa6-47be-bd0d-e043d84920f1 v2,
score 17.0, dist 23.0 m, area 767.3 m2,
Overture height 4.295090675354004, name 'Newport Masonic Hall', evidence ['dist 23.0m'].
NRHP point [-75.60815734599998, 39.71373139700006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.60775435000001, 39.713620739999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 7.4 m, total 9.6 m. Main eave 7.4/ridge 9.6, wing eave 3.6/ridge 5.4, 1958 arch addition approximated as gable ridge 6.2 m, from photo/text; Overture height 4.30 m is wing-scale, not total.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled above and in the sculpt.py docstring.

## Judge reviews

# Judge NJ35 — 93000628

Final scores: 3.5/3.5/3.5/4.0/4.0 = 3.70
Verdict: PASS
Largest discrepancy: 1958 arch-roofed addition approximated as a steep gable, and bricked-up auditorium openings shown as open dark windows.
footprintProblem: none

Massing/roof 3.5: two-story five-by-three-bay main block, long one-story rear wing and large south addition give correct T-plan; main gable is plausible, but wing roof is steep and the 1958 arch roof is a gable. Openings/bays 3.5: north five second-story sash, display windows, outer commercial doors and central double door correct; gable-end segmental windows and lunette/vent present, wing door/small window sequence broadly right but infilled openings not shown bricked/glass-block. Features 3.5: pedimented portico, pent roofs, wing pilasters, cornice and stone-foundation band present; portico columns round not square brick, reentrant shed projections are plain boxes, cornerstone absent. Materials/color 4.0: WALL dark red-brown brick [0.42,0.24,0.20] brick texture and dark asphalt ROOF [0.30,0.30,0.32] match text (palette, not beige render). Footprint fit 4.0: reassigned from adjacent Newport National Bank (NRHP point) to exact-name 'Newport Masonic Hall' T-plan footprint; modelled plan area matches. Identity confidence: confident - exact other-name plus T-plan, bank correctly excluded.
Identity: confident
