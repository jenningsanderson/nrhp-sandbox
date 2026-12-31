---
nrhp_ref: '78001083'
name: First Christian Church
state: idaho
county: nez-perce
city: Lewiston
address: 7th Ave. and 7th St.
gers_id: 21e87aa6-e5c9-4779-b5f3-3b1fd328de84
overture_version: 4
status: finished
held_reason: null
lon: -117.022687125
lat: 46.413815112500004
eave_height_m: 8.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001083
sculpt: sculpt.py
anchor:
  lon: -117.022687125
  lat: 46.413815112500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a0c03bf974415dc0a72787aaf3344740d314014e6f415dc042ec4ca1f334474062b8df466f415dc0dfc5fb71fb344740d649c7e674415dc0d9c00c7cfb344740ca28e0e874415dc07baa9e27f934474059c922a875415dc00f6a7528f93447408248d0a975415dc09396804ef73447404dc2e0f574415dc0fed6a94df7344740a0c03bf974415dc0a72787aaf3344740
  bbox:
  - -117.0228066
  - 46.413685
  - -117.0224168
  - 46.4139247
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 78001083 — First Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Neo-Classical Revival beige pressed brick church 82x82 ft (25x25 m), dome 28 ft (8.5 m) diameter, two similar facades on 7th Ave and 7th St, three bays, inset center bay four Ionic columns supporting pedimented gable, all facade openings round-arched stained glass, entry behind columns. Photo Seventh Avenue side from southeast: portico, dome with lantern, side windows two levels, chimneys.

## Match decision

Chosen 21e87aa6 v4 (score 90, point-in-footprint); main square 26.5x26.5 m modeled (text 25 m, footprint incl portico/annex), west annex strip demoted. Rejected e4c881d8 neighbor and named Truth Baptist.
Anchor = footprint ring vertex-mean (-117.022687125, 46.413815112500004), never the NRHP point
(-117.022589402, 46.413754211000025).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.5x26.5 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 8.6 m / total 14.6 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.8, 0.7, 0.55, 1], roof [0.45, 0.42, 0.38, 1], accent [0.92, 0.9, 0.84, 1], texture brick.
Gaps: Which facade is 7th Ave vs 7th St: porticos modeled south+east per photo from southeast; dome drum simplified. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 78001083

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Dome is a low cone on a drum rather than a true dome and the east portico lacks the pedimented gable of the south facade, though text says the two facades are similar.
footprintProblem: none

82ft square beige-brick mass on point-in footprint, round-arched openings on both street facades, four-column porticos, dome/lantern and chimneys match photo/text; west annex is demoted.
