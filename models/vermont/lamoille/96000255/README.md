---
nrhp_ref: '96000255'
name: Peoples Academy--Copley Building, Grout Observatory and Community Bandshell
state: vermont
county: Lamoille
city: Morristown
address: 5 Copley Ave.
gers_id: c79d2b6d-3068-4066-97d0-093d3da68be0
status: held
held_reason: "below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Only the Copley\
  \ Building is modelled from the merged 6,125 m2 campus footprint: Grout Observatory and Community Bandshell\
  \ (named contributing resources) remain absent \u2014 honestly flagged rather than invented, but the\
  \ listed complex is incomplete and footprint fit stays below the pass bar."
footprint_problem: 'merged campus footprint (6125m2: Copley + 1951 north wing + gym + 1958 east/south
  wings in one polygon); Copley Building identified as westernmost 44m lobe and modelled only; observatory/bandshell
  flagged not placed (stage 5: no separable lobe, small candidates unidentified and area-mismatched)'
lon: -72.59004833513514
lat: 44.56277487027027
eave_height_m: 11.0
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000255.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000255.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000255
quality:
  verdict: HELD
  score: 3.5
  footprint_fit: 2.5
  sculptor_agent: d8f7649a-4013-4588-ab68-ec61acbb9cee
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  held_reason: "below judge pass bar (mean 3.5, verdict HELD); ships with quality noted; Only the Copley\
    \ Building is modelled from the merged 6,125 m2 campus footprint: Grout Observatory and Community\
    \ Bandshell (named contributing resources) remain absent \u2014 honestly flagged rather than invented,\
    \ but the listed complex is incomplete and footprint fit stays below the pass bar."
sculpt: sculpt.py
anchor:
  lon: -72.59004833513514
  lat: 44.56277487027027
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000026000000ba3ebd63c22552c0efaf79b02048464000694991c62552c0797f171120484640a1f07e81c52552c0d3fb219111484640c40b7d0bc62552c0df05007d114846407d00f7e1c52552c0c3de1f4a0f484640937b702dc92552c0f8dd74cb0e48464052a3eb1dc92552c00b07e7f80d484640d4f19881ca2552c06ae10dc40d4846401c45d61aca2552c0e4576254084846407590d783c92552c0968c086b08484640c9772975c92552c00ef1b4a10748464004c18822c92552c0c62a4aae074846406ffe15e8c92552c0b5f3a21b064846408e379e74c72552c0feabd8a903484640627836f5cb2552c07b71981e034846404b390433cb2552c005c82b6bf6474640f98ed085c72552c0ab4e18def64746401d37a1b5c72552c03f027ff8f9474640d0b3fe3bc72552c0b67a9807fa47464064fd0ba9c72552c05f1ca6c700484640852bfb09c22552c0dc7f09810148464020aba5cac12552c0132faaa0fd474640d5daea28bd2552c00de2033bfe474640b1d35977bd2552c0763e970403484640d53c47e4bb2552c0ab23473a034846403b6178dbbb2552c03a26e6b40248464041dfcc9eba2552c09f8f32e202484640a088450cbb2552c001857afa08484640eb41f79bbf2552c04f988b5308484640275aa8ebbf2552c071a47dbd0c4846407a2178d7b42552c0ff582d550e48464085cc9541b52552c0192ce63114484640399787f1bf2552c044b1cba612484640334d7dc5bf2552c0c8258e3c10484640f7bb66a8c02552c08736001b10484640030b60cac02552c098c9cbf51148464014e97e4ec12552c0a4d3a9e111484640ba3ebd63c22552c0efaf79b020484640
  bbox:
  - -72.5905736
  - 44.5622076
  - -72.5891627
  - 44.5634976
publishable: false
---

# 96000255 — Peoples Academy--Copley Building, Grout Observatory and Community Bandshell

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` (`stage-5-render.png`) and regression-checked
against stage 3. **Stage-3 judge scores below; no stage-5 score claimed —
awaiting independent re-judge.**

## Evidence (nomination Text Section 7 read; Photos viewed; cache-lamoille)

- 1927-28 Copley Building, 60x145ft, 2-story+raised basement Classical Revival, tapestry brick Flemish bond, limestone trim, granite base, flat built-up roof, parapet with stone coping/balustrade (Sec.7, photo 1 viewed)
- 19-bay symmetrical facade: 3-bay end panels + central entrance pavilion + 5-bay flanking sections; ends 12 bays; narrow 3-sash 8/8 windows, basement 8/8
- Six giant limestone Corinthian columns, entablature, Palladian-motif clock pediment with urns, carved frieze, recessed 3-bay porch, oak French doors, iron balustrade/lanterns
- Auditorium protrudes ~12ft at rear with giant round-arch windows; Grout Observatory (15ft dia brick cylinder, rotating dome) and half-octagonal bandshell are separate contributing buildings

## Match decision

Chosen c79d2b6d score67.7 dist1.1m name 'Peoples Academy' polygon-overlap 0.96, but merged campus — see footprintProblem. Small in-polygon candidates ba23fef7/cbe3a9fd/c1aa01e7 are campus outbuildings/wings, not the Copley Building. Anchor = footprint ring vertex-mean (-72.59004833513514, 44.56277487027027), never the
NRHP point (-72.59042367450522, 44.56266161059688). Footprint problem: merged campus footprint (6125m2: Copley + 1951 north wing + gym + 1958 east/south wings in one polygon); Copley Building identified as westernmost 44m lobe and modelled only, later wings/observatory/bandshell not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave/parapet 11.0m, pediment 13.2m from 2 stories+raised basement+photo; Overture height 11.8m consistent.
Gaps/inference: Observatory/bandshell flagged, not placed (stage 5, see below), and post-1951 wings not modelled (merged footprint, exact lobes unverified); carved lettering/urns plain, Corinthian capitals simplified.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof 4.0,
openings_bays 3.5, features 3.5, materials_color 3.5, footprint_fit 2.5).
Largest discrepancy: only the Copley Building modelled from the merged
6,125 m2 campus footprint -- Grout Observatory and Community Bandshell
absent, end elevations 6 window bays vs documented 12.

Stage-5 changes: end elevations rebuilt at the documented 12 bays
(narrow 0.85 m units for the 3-sash 8/8 windows, basement 8/8 row
included, regular rhythm both ends). Observatory/bandshell: **flagged,
not placed** -- footprint evidence does not allow honest placement: the
merged polygon has no separable circular (observatory, 15 ft dia,
~16 m2 plan) or half-octagonal (bandshell) lobe, and the small
in-polygon candidates in the index (33.7 / 150.5 / 52.8 m2, unidentified)
do not match the observatory's plan area, so assigning them would invent
identity. They need a separable footprint or survey position before
modelling; later wings likewise not forced into the historic model.

Regression/detail pass vs stage 3: Copley block dimensions (60x145 ft),
19-bay front, portico/pediment, auditorium protrusion, parapet/bands/
quoins and palette unchanged; end windows regular, no
overlapping/irregular openings, no unevidenced geometry added. Rendered
(`stage-5-render.png`) and compared with stage 3: 12-bay end rhythm
visible. `candidate.gltf` verified identical to `rounds/stage-5.gltf`.
**Verdict pending independent re-judge; status unchanged (held), no new
score claimed.**
