---
nrhp_ref: '01001304'
name: Nu Art Theatre
state: idaho
county: latah
city: Moscow
address: 516 S. Main St.
gers_id: 96e0a4ff-1fe8-4bce-89de-198c9a094f21
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00091455
lat: 46.73056846666666
eave_height_m: 8.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01001304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01001304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01001304
sculpt: sculpt.py
anchor:
  lon: -117.00091455
  lat: 46.73056846666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d07b084f0d405dc0bc15d396845d474031e47dc113405dc0bc15d396845d4740fc43e9c113405dc0d64fa4a0805d47407db1f7e20b405dc04190cd9f805d47407db1f7e20b405dc02756fc95845d4740d07b084f0d405dc0bc15d396845d4740
  bbox:
  - -117.0012059
  - 46.7304878
  - -117.0007255
  - 46.7306088
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01001304 — Nu Art Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-6 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

1935 two-story rectangular Art Deco brick theatre facing west between adjoining commercial buildings, ground floor two double glass doors either side of fixed panel, large fixed windows each side with wooden doors outboard, variegated red/tan brick framing, dark-brown brick pilaster ends, shallow metal canopies, rectangular marquee curved corners, yellow/brown vertical neon sign rising above flat roof stepped parapet, recessed light-brown center section above roofline framing sign, dark-brown strips highlighting two vertical windows either side of sign, variegated side sections with decorative quoins and round window low in each, rear red brick doors, chimney NE corner flat roof. Photo 1 of 5.

## Match decision

chosen 96e0a4ff named Nuart Theatre-Christ Church score18.3 dist37.6m area490m2 south of Kenworthy, over top-scored Kenworthy footprint 5382cc05 which belongs to 01001305; name/address identity convergence. Chosen 96e0a4ff-1fe8-4bce-89de-198c9a094f21 v2 score 18.3, dist 37.6 m,
area 490.0 m2. Anchor = footprint ring vertex-mean (-117.00091455, 46.73056846666666),
never the NRHP point (-117.00126016499996, 46.73094671400003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 8.2 m / total 10.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.62, 0.42, 0.32, 1], roof [0.36, 0.32, 0.30, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Flat roof rebuilt as roof-coloured slab inside parapet (no brick texture on roof), stepped front parapet with recessed light centre panel, facade glass dark glazing and vertical sign pale trim with dark lettering bars (no flat yellow), marquee on grounded supports. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: none. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Stage-6 fix (judge defects)

Marquee enlarged to 3.4 m projection x 8.8 m wide with dark fascia lettering band on front/sides, roof slab, and two grounded support columns. Vertical sign rebuilt as a tall perpendicular neon blade (dark body seated on the marquee and embedded in the facade, rising to 12.85 m) with pale neon letter bars on both broad faces and a neon west edge strip, replacing the pale flat cross. Openings proud, plain sash dark glazing [0.10,0.14,0.18], nothing floating. FOOTPRINTS/anchor (ring vertex-mean incl. closing vertex) unchanged; footprintProblem: none. Candidate = `rounds/stage-6.gltf` (byte-identical, render-verified front vs stage-5, no regression); status remains held pending re-judge.

## Judge reviews

Scores: 3/3/3/2.5/3.5 = 3.00
Verdict: HELD
Largest discrepancy: Brick texture covers flat roof; facade glass/sign in flat yellow, stepped parapet weak
footprintProblem: none
Final scores: 3.5/3/3/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Flat roof, stepped parapet, round windows and dark glass fixed, but marquee is undersized and vertical sign reads as a pale cross rather than tall neon blade
footprintProblem: none
Final scores: 3.5/3.5/3.5/3/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Stage-6 enlarged marquee and tall perpendicular neon blade fix stage-5 pale-cross sign with no regression, but marquee fascia is dark vs light photo fascia on invented thin support columns, and uniform brown brick lacks variegated/dark-pilaster/light-centre contrast, quoins and shallow canopies
footprintProblem: none
