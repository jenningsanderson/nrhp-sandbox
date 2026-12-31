---
nrhp_ref: '78001076'
name: McConnell-McGuire Building
state: idaho
county: latah
city: Moscow
address: Main and 1st Sts.
gers_id: 8fa8df70-886e-4e7e-9526-095fb7a3d037
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.0010014
lat: 46.73348315
eave_height_m: 12.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001076
sculpt: sculpt.py
anchor:
  lon: -117.0010014
  lat: 46.73348315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004dfcac8d0c405dc0ddc77663e65d47400d22084614405dc037cbc05ce65d4740f0c3414214405dc0e7a2c629df5d4740c45dbd8a0c405dc08e9f7c30df5d47404dfcac8d0c405dc0ddc77663e65d4740
  bbox:
  - -117.0012374
  - 46.7333729
  - -117.0007655
  - 46.7335934
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001076 — McConnell-McGuire Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Three-story stone building, cast-iron ornament; facade three bays demarcated by iron pilasters, each bay three pairs of double-hung sash in upper stories, third-story round iron arches with keystones (modelled as plain flat sash), lion-head/bust tympanums, galvanized-iron cornice and stone parapet, left side first-story semicircular stained-glass windows and side entry at rear, first story altered with covered columns/mezzanine, original parapet pediment gone. Photo: front view from northwest, long north facade and shorter west side with fire escape.

## Match decision

Nearest footprint 36.0x24.4m at Main/1st corner matches photo proportions (long 3-bay facade, shorter side); no competing candidate of this size. Chosen 8fa8df70-886e-4e7e-9526-095fb7a3d037 v1 score 38.2, dist 1.8 m,
area 872.9 m2. Anchor = footprint ring vertex-mean (-117.0010014, 46.73348315),
never the NRHP point (-117.00126024499997, 46.733421521000025).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 12.6 m / total 13.4 m from nomination form, documented dimensions
and photo proportion. Wall [0.6, 0.52, 0.42, 1], roof [0.4, 0.38, 0.36, 1], accent [0.10, 0.14, 0.18, 1], texture ashlar.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Plain roof-material cap behind a stone parapet with trim coping, galvanized cornice band with brackets, third-story round arches with keystones and lion-head tympanum discs, cast-iron pilasters with capitals, taller paired sash and arched side stained glass; undocumented chimney removed. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.74, 0.65, 0.52, 1], roof [0.34, 0.33, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture ashlar; eave 12.6 m / total 13.4 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

Stage-6 fix: cast-iron pilasters rebuilt in proud trim with capitals/bases on all faces (were wall-material, invisible), lion-head medallions as proud trim blocks on the dark third-story arches, galvanized cornice prouder with a dentil course, wider paired sash and denser side/rear rhythm. Candidate = `rounds/stage-6.gltf` (byte-identical); no stage-4. Awaiting final re-judge.

## Judge reviews

# Independent judge — stage-3 — 78001076 McConnell-McGuire Building

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3.5
- features: 2.5
- materials/color: 3
- footprint fit: 3.5
- mean: 3.10

## Verdict
HELD

## Largest discrepancy
Flat brown slab roof with no stone parapet/galvanized cornice and no third-story round arches, lion-head tympanums or cast-iron pilaster ornament; identity rests on paired sash and awnings alone.

## footprintProblem
none

Three-story long block, 3-bay paired upper sash and ground awnings match photo; side face sparse.

## Independent re-judge (stage-5 candidate)

Stone parapet, plain flat roof, third-story round arches and paired upper sash now read on the long facade; ornament claimed in the fix is mostly invisible at render scale, so not credited as fixed.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Cast-iron pilasters, lion-head tympanums and galvanized cornice barely read, and side elevations have sparse narrow sash
footprintProblem: none

## Stage-6 fix (fixer round, scores/verdict unchanged)

Cast-iron pilasters rebuilt in proud trim with capitals/bases on all faces (were wall-material, invisible), lion-head medallions as proud trim blocks on the dark third-story arches, galvanized cornice prouder with a dentil course, wider paired sash and denser side/rear rhythm. Candidate = `rounds/stage-6.gltf` (byte-identical), built by clean standalone `sculpt.py` (FOOTPRINTS/anchor unchanged); render-verified front/ends/plan, z-buffered texture-aware. Awaiting final re-judge; ships either way.

## Independent final re-judge (stage-6 candidate)

Proud pilasters with capitals/bases, lion-head medallion blocks on the third-story arches, dentilled galvanized cornice and wider paired sash now read on the long facade, with denser side/rear rhythm and no footprint change. Ground floor remains dark storefront slabs without the photo's awnings/covered columns, cream pilasters over-read against same-tone stone/iron, and side elevations stay plainer than the arched, fire-escaped side in the photo.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Ground floor is plain dark storefront slabs lacking the documented awnings and covered columns, and ornament reads as cream trim rather than cast iron/stone
footprintProblem: none
