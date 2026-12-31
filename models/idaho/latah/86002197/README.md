---
nrhp_ref: '86002197'
name: American Legion Cabin
state: idaho
county: latah
city: Potlatch
address: US Alt. 95
gers_id: 59f1118f-3232-4c3e-a820-dc155e819426
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.89026039000001
lat: 46.921229870000005
eave_height_m: 3.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002197
sculpt: sculpt.py
anchor:
  lon: -116.89026039000001
  lat: 46.921229870000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000bd885baaf7385dc0646bc71eeb7547404b129557f8385dc0b7692222eb7547407b96314ff8385dc0519841c6ed7547408c6e1860fa385dc009d2d6d2ed7547405cea7b68fa385dc028af3a17eb7547409187742efb385dc0116d6c1beb7547403268322dfb385dc0d53a1680eb7547409d5d0883fc385dc010f7a287eb75474014d62192fc385dc007d15ad1e67547409f419eb8f7385dc0435fd5b4e6754740bd885baaf7385dc0646bc71eeb754740
  bbox:
  - -116.8904157
  - 46.9211031
  - -116.8901163
  - 46.9213203
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002197 — American Legion Cabin

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-one-half-story L-shaped log bungalow, gable overhang roof with exposed log rafters, wood shake roof, faces north, original main door off-center west, new north door, east French doors formerly to removed porch/balcony, gable-post portico with two log posts on north, stoop porch east, north single five-light sash, south nine casements, east mixed sash/casements, concrete foundation, large stone chimney in photo. Photo view from north.

## Match decision

Point-in-footprint score 90; outline L-shape with north front wing matches photo and description. Chosen 59f1118f-3232-4c3e-a820-dc155e819426 v4 score 90.0, dist 0.0 m,
area 425.7 m2. Anchor = footprint ring vertex-mean (-116.89026039000001, 46.921229870000005),
never the NRHP point (-116.89027930799995, 46.921139922000066).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.6 m / total 7.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.42, 0.28, 0.17, 1], roof [0.34, 0.28, 0.2, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Log construction reads via protruding log-course bands and corner log ends; large tapered stone chimney seated through the roof, north gable-post portico with log posts/rail/steps, east stoop porch and French doors, panelized shake roofs. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.48, 0.32, 0.19, 1], roof [0.38, 0.3, 0.21, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 3.6 m / total 7.4 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

Stage-6 fix: chimney rebuilt as a large 2.3 m tapered stone stack in dark stone tone with dark mortar courses (was a small pale trim stack); roofs lightened to weathered shake grey-brown with ridges lowered and overhangs trimmed so log walls/portico dominate. Candidate = `rounds/stage-6.gltf` (byte-identical); no stage-4. Awaiting final re-judge.

## Judge reviews

# Independent judge — stage-3 — 86002197 American Legion Cabin

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3.5
- openings/bays: 3
- features: 2.5
- materials/color: 2.5
- footprint fit: 4
- mean: 3.10

## Verdict
HELD

## Largest discrepancy
Log construction does not read (fine brick-like texture), roof planes oversized/dark, pale plain chimney vs large stone chimney, north gable-post portico reduced to a thin slab.

## footprintProblem
none

L-shaped 1.5-story massing, casement rhythm and point-in-footprint outline match photo.

## Independent re-judge (stage-5 candidate)

Log-course bands/corner ends, north portico and east stoop now read and L massing matches, but materials/roof scale and chimney keep it below the bar.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Chimney remains a small pale stack rather than the large stone chimney, and oversized dark roofs dominate the log walls/portico
footprintProblem: none

## Stage-6 fix (fixer round, scores/verdict unchanged)

Chimney rebuilt as a large 2.3 m tapered stone stack in dark stone tone with dark mortar courses (was a small pale trim stack); roofs lightened to weathered shake grey-brown with ridges lowered and overhangs trimmed so log walls/portico dominate. Candidate = `rounds/stage-6.gltf` (byte-identical), built by clean standalone `sculpt.py` (FOOTPRINTS/anchor unchanged); render-verified front/ends/plan, z-buffered texture-aware. Awaiting final re-judge; ships either way.

## Independent final re-judge (stage-6 candidate)

Chimney is larger and darker with mortar courses and roofs are lightened weathered grey-brown; log-course walls, north gable-post portico, east stoop and L-plan retained with no footprint change. The chimney still reads as a brown banded stack rather than the large rough stone chimney in the photo, and the smooth oversized roof planes still dominate the low log walls, with exposed log rafters/eave detail absent.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Chimney reads as a brown banded stack, not large rough stone, and smooth oversized roof planes still dominate the log walls and portico
footprintProblem: none
