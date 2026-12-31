---
nrhp_ref: '79000793'
name: First United Methodist Church
state: idaho
county: kootenai
city: Coeur d'Alene
address: 618 Wallace Ave.
gers_id: ded3c090-4f94-4999-8efa-7fdaadbb77db
overture_version: 2
status: held
held_reason: 'awaiting independent judge'
footprintProblem: too-big
identity_confidence: medium-high
lon: -116.773335442
lat: 47.676223150
eave_height_m: 9.2
total_height_m: 17.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000793.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000793.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000793
sculpt: sculpt.py
anchor:
  lon: -116.773335442
  lat: 47.676223150
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000f8d7971183315dc08432e8df89d647402e782c1183315dc043ed6de987d64740ca8745b181315dc043ed6de987d64740ca8745b181315dc007b5dfda89d647400cf3d4d97f315dc09c74b6db89d647400cf3d4d97f315dc049206f0388d6474030e6f8b27e315dc0dedf450488d6474030e6f8b27e315dc0f57700d589d64740fb4564b37e315dc0c36bf2ef8ed64740e48233f87b315dc0582bc9f08ed64740e48233f87b315dc06a9cf28d8dd64740d588aaa976315dc0ff5bc98e8dd64740a0e815aa76315dc0df30766792d64740ab03c53478315dc04a719f6692d64740e0a3593478315dc0cd3b4ed191d64740a9f4b8147c315dc0387c77d091d64740a9f4b8147c315dc07b9f4f8990d64740c560b47d7e315dc0e6df788890d64740c560b47d7e315dc026f7e05a92d64740adbc89c67f315dc026f7e05a92d64740771cf5c67f315dc00eddec0f94d64740e7f9788d82315dc00eddec0f94d647401c9a0d8d82315dc0c1e9b87592d64740c337031283315dc0c1e9b87592d64740f8d7971183315dc08432e8df89d64740
  bbox:
  - -116.7736249
  - 47.6760227
  - -116.7728676
  - 47.6763935
---

# 79000793 — First United Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

white pressed brick First United Methodist, stepped gabled facade, low and high towers mock battlements taller spire lower hipped finial, cruciform plan shallow transepts stepped gables, terra-cotta window arches varied segmental/flat/Tudor/Gothic, stained tracery, education building added right rear 1957. Photos front north tall tower east low west, view northeast.

## Match decision

merged Saint Thomas outline contains UMC west portion, NRHP point in west/north portion; church inset west, east/south fabric demoted; education addition demoted low.
Anchor = footprint ring vertex-mean (-116.773335442, 47.676223150), never the NRHP point
(-116.77347975899994, 47.676343958000075). Overture 2026-12-16.0, GERS ded3c090-4f94-4999-8efa-7fdaadbb77db v2,
score 90.0, dist 0.0m, area 1159.2m2.
footprintProblem: too-big. Identity confidence: medium-high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 9.2 m / total 17.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.85, 0.83, 0.79, 1], roof [0.31, 0.29, 0.27, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: merged outline named for neighbouring church; inset position from point/front north strip. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Demoted merged-block slab shrunk (24x26m -> 14x16m) and lowered to 1.2m; tall-tower spire slender (2.76m base to 17.5m) with louver slats, low tower hipped cap + finial, mock battlements at all tower corners.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.
