---
nrhp_ref: '78001088'
name: Twenty-One Ranchhouse
state: idaho
county: nez-perce
city: Lewiston
address: S of Lewiston at 7570 Waha Rd.
gers_id: 98a5c817-2d51-47ff-9f96-734f4cf11c4c
overture_version: 4
status: finished
held_reason: null
lon: -116.85912175
lat: 46.223973325
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001088
sculpt: sculpt.py
anchor:
  lon: -116.85912175
  lat: 46.223973325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001ff46c56fd365dc0c7702b73a91c47403e8cb564fa365dc00f379666a91c474003d0285dfa365dc02bfc19deac1c4740e437e04efd365dc04e76d8e9ac1c47401ff46c56fd365dc0c7702b73a91c4740
  bbox:
  - -116.8592125
  - 46.2239197
  - -116.859031
  - 46.2240269
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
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

# 78001088 — Twenty-One Ranchhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.
Match confidence: high (point-in-footprint).

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-a-half-story Queen Anne ranch house, fancy cut shingles upper, shed porch hand-hewn columns/brackets/denticulated cornice length of east facade wrapping north, pediment over porch steps, stick balustrade, double-hung sash, Queen Anne door window/beveled transom, SE two-story bay terminating gable, NE second-story turreted balcony turned column/gingerbread finial roof, broad gabled roof, north/south outset two-story bays with gables. Photo front from southeast.

## Match decision

Chosen 98a5c817 v4 (score 90, point-in-footprint, 14.0x11.8 m); rejected small outbuilding NW. Barn north not modeled.
Anchor = footprint ring vertex-mean (-116.85912175, 46.223973325), never the NRHP point
(-116.85912729499995, 46.223948679000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.0x11.8 m model on footprint axes (u at 0°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept sparse, no invented grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.4 m / total 9.8 m from nomination form, documented
dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.88, 0.84, 0.76, 1], roof [0.4, 0.36, 0.32, 1], accent [0.6, 0.5, 0.4, 1], texture wood.
Gaps: Turret balcony modeled as cylinder+cone finial (not statue); bay positions per text/photo. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 78001088

Independent critical judge (did not sculpt this model). Rendered stage-3 in
4 rotations (az0/90/180/270) and compared against nomination Section 7 text
and Photos sheet in cache-tranche2-5, plus the match record in README.md.
Renderer painter ordering/default wall colour obscure some openings, so
materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE and openings from
geometry calls. Pass bar: mean>=3.5, no category<3, footprint>=3; merged/
complex/assumptive footprints are capped below 3.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: East porch does not wrap north, pediment over porch steps and gingerbread finial are missing, and fancy-cut upper shingles are not distinct.
footprintProblem: none

Point-in footprint, broad gabled 2.5-storey house, east shed porch on columns, SE two-storey bay, NE turreted balcony cone and north outset bay match text/photo.
