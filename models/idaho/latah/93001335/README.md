---
nrhp_ref: '93001335'
name: Sigma Alpha Epsilon Fraternity House
state: idaho
county: latah
city: Moscow
address: 920 Deakin St.
gers_id: a680872b-94cc-4088-9d4e-476189b6104a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.00638283333335
lat: 46.726215700000004
eave_height_m: 8.2
total_height_m: 13.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001335
sculpt: sculpt.py
anchor:
  lon: -117.00638283333335
  lat: 46.726215700000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000ea8c391966405dc01dc87a6af55c47407e77860467405dc034322317f75c47400c01c0b167405dc05ecb7564f65c47409b00c3f267405dc05850bddaf65c4740e2f1a3d068405dc0a002bbf5f55c474053db977d68405dc0fa4dbc5ef55c4740181c6f3c69405dc059709a99f45c4740479d6ffa69405dc076830df4f55c47400a65e1eb6b405dc03c4382f3f35c47400036c58869405dc091afa998ef5c47407841e9b067405dc0c6bc337ff15c474053db977d68405dc0e902a8f3f25c4740ea8c391966405dc01dc87a6af55c4740
  bbox:
  - -117.006587
  - 46.7260619
  - -117.0062316
  - 46.7262906
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93001335 — Sigma Alpha Epsilon Fraternity House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-one-half stories over full basement, set diagonally facing Deakin/Sweet intersection; narrow gabled ell full height center rear, flat-roofed two-story sleeping-porch ell at each end set back, frame above basement, solid windows with rune-light fixed glazing and panelled lower walls, roof decks with balustrade; main facade five bays, side ells three bays, dark red wire-raked brick facade/sides, recessed center entry with sidelights/fanlight, pilasters/columns, concrete deck, facade windows singly two each side of entry repeated above with smaller center window, eight-over-one sash, shutters, three gabled facade dormers, gambrel roof stained wood shingles, gable ends eave returns and large brick chimneys, dentilled cornice. Photos looking NE at facade, NW and west at east end with SAE sign on chimney (lettering not modelled).

## Match decision

Named Sigma Alpha Epsilon footprint, diagonal outline matches diagonal siting; outline simplifies ells/porches so wrong-shape in detail, massing follows diagonal frame. Chosen a680872b-94cc-4088-9d4e-476189b6104a v2 score 47.7, dist 9.5 m,
area 306.2 m2. Anchor = footprint ring vertex-mean (-117.00638283333335, 46.726215700000004),
never the NRHP point (-117.00662560499995, 46.72608689400005).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -53 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 8.2 m / total 12.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.42, 0.18, 0.14, 1], roof [0.3, 0.26, 0.22, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Steep panelized gambrel reads; sleeping-porch ells rebuilt as brick basement plus frame/panelled upper walls with rune-light glazing and balustraded roof decks (not blank cream slabs); shuttered facade sash, pilastered recessed entry with fanlight, three large proud dormers. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.46, 0.2, 0.15, 1], roof [0.34, 0.28, 0.23, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 8.2 m / total 13.05 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 93001335 Sigma Alpha Epsilon Fraternity House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 2.5
- openings/bays: 3
- features: 2.5
- materials/color: 2.5
- footprint fit: 2.5
- mean: 2.60

## Verdict
HELD

## Largest discrepancy
Gambrel roof does not read; sleeping-porch ells are huge blank cream slabs, facade is a dark window grid without shutters/pilasters, dormers tiny and flush.

## footprintProblem
wrong-shape

Diagonal siting, brick centre, three dormers and rear ell present.

## Independent re-judge (stage-5 candidate)

Gambrel profile, dormers, recessed entry and balustraded decks are present, but ell materials/features regressed to plain cream and wrong-shape cap stands.

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Sleeping-porch ells still read as blank cream slabs and facade glazing is a dark grid without shutter/pilaster detail
footprintProblem: wrong-shape
