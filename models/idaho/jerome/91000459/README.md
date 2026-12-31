---
nrhp_ref: '91000459'
name: Hazelton Presbyterian Church
state: idaho
county: jerome
city: Hazelton
address: 310 Park Ave.
gers_id: 1279a9fd-e6ba-4b18-bd96-08f6db5fa64b
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.135760875
lat: 42.594954
eave_height_m: 4.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000459.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000459.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000459
sculpt: sculpt.py
anchor:
  lon: -114.135760875
  lat: 42.594954
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008f8d40bcae885cc05f5feb52234c454047c7d5c8ae885cc0724f57772c4c4540c971a774b0885cc0724f57772c4c4540c971a774b0885cc02cd7db662a4c45405ea10f96b1885cc05b5b785e2a4c45408d25ac8db1885cc0b2b96a9e234c4540e1b37570b0885cc08335cea6234c4540e1b37570b0885cc05f5feb52234c45408f8d40bcae885cc05f5feb52234c4540
  bbox:
  - -114.135839
  - 42.594828
  - -114.135665
  - 42.595107
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91000459 — Hazelton Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-story Gothic church 1916 facing north, cross-gabled original block sanctuary cross-axis entrance oriented west, bell tower northeast corner primary entrance in tower, slight gabled west altar projection, additions south under cross-gabled H form slightly lower same pitch, clapboard walls cedar/asphalt shingle roofs concrete foundation, north tripartite peaked-head window, three peaked windows east, small peaked pair west projection, addition windows east/south/west, peaked tripartite second-floor south, cross-bracing under eaves exposed rafters, belfry steep hipped/pent roof louvered openings. Photos north, southwest, northeast.

## Match decision

Chosen 388m2 H-shaped outline at 10.2m contains original church plus 1940s/1989 additions; whole complex modelled simplified, so complex. Chosen 1279a9fd-e6ba-4b18-bd96-08f6db5fa64b v4 score 29.8, dist 10.2 m,
area 388.4 m2. Anchor = footprint ring vertex-mean (-114.1357609, 42.5949540),
never the NRHP point (-114.135543112, 42.595022415000074).
footprintProblem: complex

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u=east, v=north);
   documented size inset with demoted plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/cupolas as
   documented; lettering not modelled. Two-tone split kept where stone walls meet
   shingle/clapboard/stucco gables.

Heights eave 4.4 m / total 8.6 m from documented dimensions, documented wall
heights where given, and photo proportion. Wall [0.92, 0.9, 0.85, 1], roof [0.4, 0.36, 0.32, 1],
accent [0.10, 0.14, 0.18, 1], texture clapboard; wall baseColorFactor left
white/default so the texture carries the colour.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: The north tripartite peaked-head window renders as two stacked plain rectangles and the east peaked windows lose their pointed heads entirely.
footprintProblem: too-big

Section 7/photos: 1916 Gothic cross-gabled church facing north, northeast bell tower with primary entrance, west altar projection, south additions in cross-gabled H form, clapboard walls, louvered belfry. Model has tower, cross gables, clapboard texture and long addition massing, but the 388 m2 H outline merges original with 1940s/1989 additions and the model extent stretches to about 32 m, capping footprint fit.

Fix round (stage-5): pointed-arch strip-built glazing throughout: north tripartite (tall centre, lower side lights), three east peaked windows, west altar pair, south tripartite, louvered belfry panels; south addition compressed with merged-outline remainder as dark plinth, tower lowered, eave brackets; panelized.

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: The merged H-shaped outline and roughly 32 m model extent still overstate the original church by including the south additions, and pointed glazing reads as narrow slits.
footprintProblem: too-big

Stage-5 fixes visible: pointed-arch strip-built glazing throughout — north tripartite with tall centre and lower side lights, three east peaked windows, west altar pair, south tripartite and louvered belfry panels; south addition compressed with dark plinth remainder, tower lowered, eave brackets and clapboard texture present. No regression seen; the too-big footprint cap remains.
