---
nrhp_ref: '85002156'
name: Thunborg, Jacob and Cristina, House
state: idaho
county: kootenai
city: Hayden Lake
address: Chicken Point
gers_id: a02f38d6-804c-4a68-9d07-0fb8ba134817
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.68392032666667
lat: 47.78078550666667
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002156
sculpt: sculpt.py
anchor:
  lon: -116.68392032666667
  lat: 47.78078550666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000369ce8a9c42b5dc07d8e345df4e34740359314fdc62b5dc059b21996f5e347402fb99bf1c72b5dc0f5543d4ff2e3474053399270c62b5dc0433a3c84f1e347409ae55718c72b5dc0d919f043efe34740596c938ac62b5dc01b7f47f9eee347400b42791fc72b5dc075fe92f9ece3474036e103e0c42b5dc093d5becaebe34740a269e44ec42b5dc0ec5c07bdede3474072e8e390c32b5dc0bc4e3459ede347403113fbbac22b5dc073203537f0e34740905a176dc42b5dc097ae601bf1e3474090b9d7eec32b5dc096d63accf2e347401eb63ef6c42b5dc08451a456f3e34740369ce8a9c42b5dc07d8e345df4e34740
  bbox:
  - -116.6840786
  - 47.7806333
  - -116.6837604
  - 47.7809322
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002156 — Thunborg, Jacob and Cristina, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; no stage-4, judge gate).
Status held: stage-5 fix applied, awaiting independent re-judge. Judge scores in JUDGE.md (stage-3 gate).

## Evidence (Section 7 read; Photos PDF viewed)

Log house ca1893-1902: 1.5-story gable-roofed hewn-timber full-dovetail log main block, 1.5-story single-pen saddle-notched round-log wing, 1.5-story log-framed wood-shingled shed addition, wood-shingled roofs/gable ends/shed, log and wood-frame front/rear porches, scalloped shingle starter courses, mortared stone foundation, glazed double doors replacing west window, concrete-block flue. Photo from northeast.

## Match decision

point-in-footprint score90 area415.8m2 merged complex outline; three documented elements laid out to fill it, split not outline-verified. Chosen a02f38d6-804c-4a68-9d07-0fb8ba134817 v4 score 90.0, dist 0.0 m,
area 415.8 m2. Anchor = footprint ring vertex-mean (-116.68392032666667, 47.78078550666667),
never the NRHP point (-116.68398978399995, 47.78081977800008).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at -25 degrees).
2. Openings/features: documented bay rhythm, doors and windows.
3. Refinement: bands, chimneys, porch/balcony/steps, signs/cupolas as documented;
   lettering not modelled.

Heights eave 4.4 m / total 8.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.48, 0.38, 0.28, 1], roof [0.4, 0.34, 0.28, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge defects)

Three documented log elements compacted into a joined cluster inside 415.8m2 merged outline on low plinth (no sprawl to outline edges), shed addition seated against wing, front/rear porches with grounded decks and posts carrying their shed roofs, no floating slabs. Plain sash dark glazing [0.10, 0.14, 0.18]; wall material carries baseColorFactor (wall colour) over light pattern texture so rendered colour matches documented colour without texture x baseColor double-darkening. FOOTPRINTS/anchor (ring vertex-mean) unchanged; footprintProblem: wrong-shape. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

Scores: 2/2.5/2/3/2 = 2.30
Verdict: HELD
Largest discrepancy: 415.8m2 merged outline; three log elements sprawl unverified with floating grey slabs
footprintProblem: wrong-shape
Final scores: 3/2.5/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Three log elements compacted with grounded porches, but dark roof slabs merge the elements, openings are sparse, and 415.8m2 merged outline split is unverified
footprintProblem: wrong-shape
