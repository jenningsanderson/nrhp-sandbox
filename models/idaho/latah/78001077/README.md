---
nrhp_ref: '78001077'
name: Skattaboe Block
state: idaho
county: latah
city: Moscow
address: Main and 4th Sts.
gers_id: 57d03ac2-fa38-44a6-a9fa-b23013623d4c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.0018244
lat: 46.73140145
eave_height_m: 8.6
total_height_m: 9.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001077
sculpt: sculpt.py
anchor:
  lon: -117.0018244
  lat: 46.73140145
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000008ae4d0c721405dc049caccbba05d4740e3e71ac121405dc0a43be3569c5d4740a52daef119405dc06eb257699c5d4740a55bc0151a405dc0194630c4a05d47408ae4d0c721405dc049caccbba05d4740
  bbox:
  - -117.0020618
  - 46.7313336
  - -117.0015835
  - 46.7314687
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

# 78001077 — Skattaboe Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick commercial block, rounded corner, Romanesque; second-story round-arched windows rising from brick pilasters with caps (plain flat sash modelled), wide brick banding between stories, brick cornice with round-arched recesses and square caps, all first-story openings and recessed corner entry segmental-arched, front second-story windows segmental. Photo: front corner from northeast, rounded NW corner, sign band, globe lights/filled transoms from 1972 remodel.

## Match decision

Point-in-footprint score 90, 36.5x14.9m east of Main at 4th; rounded corner at NW matches photo/caption. Chosen 57d03ac2-fa38-44a6-a9fa-b23013623d4c v2 score 90.0, dist 0.0 m,
area 532.9 m2. Anchor = footprint ring vertex-mean (-117.0018244, 46.73140145),
never the NRHP point (-117.00178370399999, 46.73139667100003).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 8.6 m / total 9.25 m from nomination form, documented dimensions
and photo proportion. Wall [0.46, 0.22, 0.17, 1], roof [0.36, 0.33, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Plain flat cap behind brick parapet (arc parapet at rounded corner), arched cornice recesses with square caps, round-arched second-story windows between capped pilasters, segmental-arched ground openings and recessed arched corner entry; misplaced white sign band replaced by brick banding. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.58, 0.29, 0.21, 1], roof [0.32, 0.3, 0.29, 1], accent [0.10, 0.14, 0.18, 1], texture brick; eave 8.6 m / total 9.25 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

Stage-6 fix: arched cornice recesses rebuilt proud of the cornice band with square caps (were sunk behind it), trim sign/story/cornice arc bands and wrapping corner windows so the rounded corner reads, corner entry moved onto the rounded-corner surface (was inside the cylinder), denser ground-floor arches, deeper pilasters with bigger caps. Candidate = `rounds/stage-6.gltf` (byte-identical); no stage-4. Awaiting final re-judge.

## Judge reviews

# Independent judge — stage-3 — 78001077 Skattaboe Block

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2.5
- materials/color: 2.5
- footprint fit: 4
- mean: 2.90

## Verdict
HELD

## Largest discrepancy
Brick-red shingle-textured flat roof and sparse small flat sash erase the round-arched second-story windows, recessed arched corner entry and arched cornice recesses.

## footprintProblem
none

Rounded NW corner and two-story brick massing correct; white band misplaced as string course.

## Independent re-judge (stage-5 candidate)

Plain parapeted roof, round-arched second-story windows, segmental ground arches and recessed corner entry replaced the tile roof/white band; pilaster/cornice detail remains weak.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Rounded corner and arched cornice recesses barely read and ground-floor openings are sparse against the photo
footprintProblem: none

## Stage-6 fix (fixer round, scores/verdict unchanged)

Arched cornice recesses rebuilt proud of the cornice band with square caps (were sunk behind it), trim sign/story/cornice arc bands and wrapping corner windows so the rounded corner reads, corner entry moved onto the rounded-corner surface (was inside the cylinder), denser ground-floor arches, deeper pilasters with bigger caps. Candidate = `rounds/stage-6.gltf` (byte-identical), built by clean standalone `sculpt.py` (FOOTPRINTS/anchor unchanged); render-verified front/ends/plan, z-buffered texture-aware. Awaiting final re-judge; ships either way.

## Independent final re-judge (stage-6 candidate)

Arched cornice recesses with square caps, deeper capped pilasters, denser ground-floor segmental arches and the corner entry on the rounded-corner surface now read, with brick massing/plan unchanged. The rounded NW corner itself still barely reads (plan shows a brick-texture disc patch at the corner), cream trim bands are stronger than the all-brick cornice/banding in the photo, and upper windows are narrow arches versus the wide segmental sash with filled transoms documented.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Rounded corner remains weak with a brick disc patch in plan, and cream trim bands contradict the all-brick cornice and banding in the photo
footprintProblem: none
