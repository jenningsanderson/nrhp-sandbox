---
nrhp_ref: '82000267'
name: Budge, Alfred, House
state: idaho
county: bear-lake
city: Paris
address: N. 1st, West at W. 1st, North
gers_id: c7923bef-2d28-450a-8afe-dac4b3b974bc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.4047055
lat: 42.228706
eave_height_m: 3.6
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000267.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000267.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000267
sculpt: sculpt.py
anchor:
  lon: -111.4047055
  lat: 42.228706
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001a8a3bdee4d95bc0377172bf431d454002486de2e4d95bc0e7374c34481d4540fb22a12de7d95bc017bce82b481d454013656f29e7d95bc0e86b96cb461d45400c74ed0be8d95bc0e86b96cb461d454024b6bb07e8d95bc066f50eb7431d45401a8a3bdee4d95bc0377172bf431d4540
  bbox:
  - -111.404788
  - 42.228629
  - -111.404594
  - 42.228766
footprint_problem: one-of-several
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000267 — Budge, Alfred, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run). Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

1880s Alfred Budge house, bewilderingly complex frame plan, 8 roofs/7 doors: main NE 1.5-story mansard rectangle end bay side entrance; south contemporary 1-story hipped/mansarded ell crossed by shallow entry porch, square bay diagonally at left corner (short tower originally above, gone); SW squarish 1-story mansarded wing; NW early utilitarian hipped/shed extensions; weathered shiplap, hip-roofed overdoors square brackets/drop finials, round-arched wall dormers breaking mansard eaves (double blind doors over front bay), coffered bays, Doric columns + ring-and-ball porch posts, Queen Anne/oval-transom doors, shaped shingles, peaked sash. Five outbuildings behind (log barn V-notched hay door/lean-to, outhouse, garage, chicken coop, log shed) not in house footprint. Photos: house distant, outbuildings, barn.

## Match decision

Chosen score 34.7 dist 5.3m area 218.6m2 16.0x15.1m L envelope = house complex; outbuildings separate candidates south/east unmodelled: one-of-several. Chosen GERS `c7923bef-2d28-450a-8afe-dac4b3b974bc` v2, score 34.7,
dist 5.3 m, area 218.6 m², Overture release 2026-12-16.0.
Anchor = footprint ring vertex-mean (-111.4047055, 42.2287060), never the NRHP point
(-111.40453034599994, 42.22868075100007).
footprintProblem: one-of-several

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 16.0×15.1 m envelope (u east),
   inset at documented scale where footprint is merged/oversize; roof form
   per nomination (true mansard/gambrel where documented).
2. Openings/features: plain dark sash/shop/door/arch openings proud of wall
   at documented counts and bay rhythm; panelized walls.
3. Refinement: bands/cornices, chimneys seated on roofs, porches/balconies
   grounded on posts/piers, dormers, documented features; no floating
   heights, no lettering, no statue/spire substitution.

Heights eave 3.6 m / total 6.6 m from nomination form,
documented dimensions and photo proportion. Palette wall [0.68, 0.6, 0.5, 1],
roof [0.32, 0.3, 0.3, 1], trim (second tone) [0.9, 0.86, 0.78, 1], dark glazing [0.12, 0.16, 0.2, 1],
texture clapboard; wall material white baseColorFactor with tinted
texture. Gaps: Sub-section split inside envelope from text; tower gone not modelled; outbuildings unmodelled. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Independent judge — 82000267

Scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: The documented mansard roofs become huge shallow hip slabs that swallow the round-arched wall dormers and bay.
footprintProblem: one-of-several

Nomination/photos: bewilderingly complex frame house, eight roofs/seven doors, mansarded main block and wings, round-arched wall dormers, square diagonal bay, porches, plus five outbuildings. Model: multiple wings/doors/dormers are attempted in the L envelope and outbuildings omitted, but roof forms are wrong, one wall is blank cream, and the composition is unreadable.

Method: Section 7 text and nomination photos from the cached tranche2-23/24 evidence were compared with z-buffered, texture-aware renders of candidate.gltf from both front corners, the rear, and aerial/plan, and with the glTF materials/bounding box directly. Categories are Massing/Openings/Features/Materials/Footprint-fit.

Fix round (stage-5, awaiting re-judge; scores/verdict above unchanged): all three mansards rebuilt as true two-slope profiles (steep flared lower slope, break course, shallow hip cap); round-arched wall dormers enlarged breaking eaves; blank cream extension re-walled shiplap; diagonal bay fenestrated with pyramid cap; overdoor porches added. Saved as rounds/stage-5.gltf, candidate.gltf byte-identical, sculpt.py no-arg reproduction verified; render-verified front/ends/plan (z-buffered, texture-aware).

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Dormers are small gabled units rather than large round-arched wall dormers, and five outbuildings are absent.
footprintProblem: one-of-several

Re-judge: all three mansards now read as true two-slope profiles with break courses, bay is fenestrated and porches added, but composition/dormers remain simplified.
