---
nrhp_ref: '79000799'
name: Davids' Building
state: idaho
county: latah
city: Moscow
address: 3rd and Main Sts.
gers_id: 665012e1-48ef-45c3-9977-6bd4405a2412
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.001
lat: 46.732133825
eave_height_m: 9.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000799.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000799.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000799
sculpt: sculpt.py
anchor:
  lon: -117.001
  lat: 46.732133825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006b15585b0c405dc0d0b359f5b95d474084c8337914405dc0d18547d1b95d47407990436914405dc004988d29b35d47405fdd674b0c405dc09885764eb35d47406b15585b0c405dc0d0b359f5b95d4740
  bbox:
  - -117.0012496
  - 46.7320301
  - -117.0007504
  - 46.7322375
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000799 — Davids' Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick department store, SE corner Third/Main, original 80x104ft, six narrow bays deep on Third plus seventh matching bay added, Main upper facade five unequal bays (narrow alternating wide, A-B-C-B-A, paired windows in wide, single in narrow, round-arched centre / segmental corner+side, plain flat sash modelled), string courses, pilasters, outset/coffered/stepped/toothed bands between stories and above second-story windows; stepped corbel table, pilaster caps and pediment cornice ornament over Main entrance removed, facade later screened (1959 aggregate panels) with restoration intended. Photos ca.1910 and ca.1959 from northwest show historic facade; 1978 screened.

## Match decision

Nearest footprint 38.1x22.9m: Main frontage 22.9m vs documented 80ft/24.4m, Third depth 38.1m vs 104ft/31.7m plus seventh bay; corner position matches. Chosen 665012e1-48ef-45c3-9977-6bd4405a2412 v2 score 39.0, dist 1.0 m,
area 848.5 m2. Anchor = footprint ring vertex-mean (-117.001, 46.732133825),
never the NRHP point (-117.00126020299996, 46.73211662300008).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 9.2 m / total 10.6 m from nomination form, documented dimensions
and photo proportion. Wall [0.58, 0.32, 0.24, 1], roof [0.4, 0.38, 0.36, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Plain parapeted flat roof (no tile texture), stepped corbel/toothed bands with brackets, pilasters, tall round/segmental-arched bays (Main A-B-C-B-A rhythm) over a glazed department-store ground floor. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.62, 0.34, 0.25, 1], roof [0.34, 0.32, 0.31, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 9.2 m / total 10.6 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 79000799 Davids' Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2
- materials/color: 2.5
- footprint fit: 3.5
- mean: 2.70

## Verdict
HELD

## Largest discrepancy
Red tile-textured flat roof, no parapet/cornice/pilasters, and small sparse sash instead of tall round/segmental-arched bays over a glazed department-store ground floor.

## footprintProblem
none

Two-story corner block proportions and string courses present; historic facade detail largely absent.

## Independent re-judge (stage-5 candidate)

Parapeted plain roof, corbel bands, pilasters and glazed department-store ground floor landed, but the defining tall arched upper bays do not read in any azimuth.

Final scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Upper-story windows remain small narrow slits instead of tall round/segmental-arched bays in the A-B-C-B-A Main facade rhythm
footprintProblem: none
