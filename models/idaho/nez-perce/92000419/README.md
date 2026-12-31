---
nrhp_ref: '92000419'
name: Thompson, Gaylord, House
state: idaho
county: nez-perce
city: Lewiston
address: 1824 Seventeenth Ave.
gers_id: 9171e150-ca4d-42bb-b24d-1fe7e5fad955
overture_version: 4
status: finished
held_reason: null
lon: -117.0052963
lat: 46.402802267
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000419
sculpt: sculpt.py
anchor:
  lon: -117.0052963
  lat: 46.402802267
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006f04f3a155405dc0ce9daa8c90334740da9da4af56405dc0d4a2998290334740da9da4af56405dc039ded38b9033474044aa831758405dc080a43e7f903347405cd5480158405dc0c4a574fa8b334740872fb88b55405dc077da1a118c3347406f04f3a155405dc0ce9daa8c90334740
  bbox:
  - -117.0053767
  - 46.4027093
  - -117.0052213
  - 46.4028488
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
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

# 92000419 — Thompson, Gaylord, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Dutch Colonial Revival, cross-gabled with broad gambrel profile each gable, concrete foundation, asphalt roof, exterior stone chimney west wall, Palladian window north gable third floor, triple-banked 12/1 windows south/east gables, bracketed bay window east first floor, curved one-story north porch across center/right bays becoming pergola wrapping NE corner to bay, Ionic columns, metal railing, door center north second floor onto porch roof, one-story covered south porch, dentil course. Photo p1 partly obscured by trees; form from text.

## Match decision

Chosen 9171e150 v4 score36.9 dist3.1m area175m2 margin over 14.2. Rejected farther unnamed houses.
Anchor = footprint ring vertex-mean (-117.005296300, 46.402802267), never the NRHP point
(-117.00541236099997, 46.40273155800003). Overture 2026-12-16.0, GERS 9171e150-ca4d-42bb-b24d-1fe7e5fad955 v4,
score 36.9, dist 3.1m, area 175.1m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 11.5x15.3 m frame u at 1.5° (see sculpt.py), roof/tower massing per nomination. Front north +v. Gambrel approximated by steep gable + flared eave band; curved porch as three straight segments.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.78, 0.72, 0.6, 1], roof [0.4, 0.34, 0.28, 1], accent [0.9, 0.87, 0.8, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); replaced steep plain gables with true broad gambrel profiles (steep lower slope, shallow upper, gambrel gable walls) on both cross axes; Palladian centre + side sash seated in north gambrel wall, triple-banked east/south gable windows, bay windows seated on bay face, porch fascia and s.cyl columns. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: none — dist 3.1m, area 175m2

## Judge reviews

# Independent judge — 92000419

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Broad gambrel profile replaced by steep plain gable; front gambrel wall/Palladian/triple-banked windows weak.
footprintProblem: none — dist 3.1m, area 175m2

Cross-gable mass, curved-porch segments, bay, stone chimney and south porch present but roof form is the defining miss.

## Independent re-judge (stage-5)

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Porch roofs are flat slabs and the south porch is a solid block; bay window and dentil course read weakly.
footprintProblem: none
