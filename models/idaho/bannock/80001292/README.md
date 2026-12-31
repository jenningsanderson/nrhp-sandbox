---
nrhp_ref: '80001292'
name: Whitestone Hotel
state: idaho
county: bannock
city: Lava Hot Springs
address: 2nd Ave. and Main St.
gers_id: 6588273a-6ac1-4077-bf9a-e3291a280ce7
overture_version: 2
status: finished
held_reason: null
lon: -112.009320725
lat: 42.6195004
eave_height_m: 8.0
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001292.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001292.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001292
sculpt: sculpt.py
anchor:
  lon: -112.009320725
  lat: 42.6195004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cade52ce97005cc0a1c84917514f45407664f6c399005cc02a503008514f45408257cb9d99005cc04113bc7c464f45400c72bca797005cc0b88bd58b464f4540cade52ce97005cc0a1c84917514f4540
  bbox:
  - -112.0093851
  - 42.6193386
  - -112.0092563
  - 42.6196622
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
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

# 80001292 — Whitestone Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Two-story stone hotel corner lot, first story rusticated terminating pair belt courses, second smooth capped pair belt courses + corbeled cornice + parapet cast-stone crenellations, pair double-arched Main St openings (lobby window / theatre entrance) approximating arcade, flat-arched second windows with awnings in photo, keystoned arches, dentil brackets, short corner entrance wall, truncated-triangle roofline ornament, balcony door double-scroll lintel rectangular balcony on consoles (floor extant), semicircular fan-light panel over main entrance. Photo: long stone block, arched ground floor short front, crenellated parapet.

## Match decision

Chosen 6588273a v2 score36.4 dist3.6m area349m2 margin over 28.2. Rejected 55d5c2fc neighbor 11.8m and cfb71a82 (Riverside vicinity block).
Anchor = footprint ring vertex-mean (-112.009320725, 42.619500400), never the NRHP point
(-112.00942715899998, 42.61959004800008). Overture 2026-12-16.0, GERS 6588273a-6ac1-4077-bf9a-e3291a280ce7 v2,
score 36.4, dist 3.6m, area 348.8m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 9.8x35.6 m frame u at 1.2° (see sculpt.py), roof/tower massing per nomination. Long axis v; Main St short front -v, long side -u. Crenellations as small parapet blocks (documented).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 8.0 m / total 9.1 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.66, 0.56, 1], roof [0.42, 0.4, 0.38, 1], accent [0.88, 0.83, 0.72, 1], texture ashlar.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

Stage-5 fix (judge defects): plain dark sash/arch openings via local seated-box helpers (outward from historic block centre, no fan/X muntins); ground floor articulated on the long elevations: double-arched openings both long sides plus Main St pair, fanlight over main entrance, balcony consoles + rail, awnings over upper windows per photo, roof-coloured cap behind the crenellated parapet. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. FOOTPRINTS/anchor unchanged. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.
footprintProblem: none — dist 3.6m, area 349m2

## Judge reviews

# Independent judge — 80001292

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 3/2/3/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Long elevation ground floor is largely blank; double-arched Main St openings and balcony/fanlight weak.
footprintProblem: none — dist 3.6m, area 349m2

Long two-story stone block, belt courses, corbelled cornice and crenellated parapet present.

## Independent re-judge (stage-5)

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Double-arched ground openings run along both long elevations where the photo long side is plainer; fanlight/balcony at the end read weakly.
footprintProblem: none
