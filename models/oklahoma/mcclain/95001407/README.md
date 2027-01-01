---
nrhp_ref: '95001407'
name: Hotel Love
state: oklahoma
county: mcclain
city: Purcell
address: 200 W. Main St.
gers_id: 85734b38-1b25-4c83-8a4f-59d0e3f01964
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: L-shaped merged footprint chosen over strip
  fragments; awaiting judge'
lon: -97.36140726666667
lat: 35.01184438666667
eave_height_m: 11.0
total_height_m: 12.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001407.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001407.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001407
sculpt: sculpt.py
anchor:
  lon: -97.36140726666667
  lat: 35.01184438666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000c5ff1d51215758c0fa00eec38b8141402a1e17d5225758c0c47762d68b814140307f2a13235758c0ea31db5f87814140e2e1e24d235758c059b8f64f81814140fb850d05225758c02906483481814140c5a05dcf215758c0d998d711878141404fb8b29f205758c02c6920f186814140ddb7b5e0205758c077d7d9907f8141403cd45ba8215758c0c5d0459e7f814140ddcb22b9215758c066440eb67d814140aec0eb8e205758c04fd42d967d8141400dc9247e205758c07daeb6627f81414061fbc9181f5758c0e9c0cd3d7f814140c190d5ad1e5758c0d7e88b738a81414066f7e461215758c0b3caf1af8a814140c5ff1d51215758c0fa00eec38b814140
  bbox:
  - -97.3615298
  - 35.0116451
  - -97.3612475
  - 35.01208
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: L-shaped merged footprint chosen over
    strip fragments; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 95001407 — Hotel Love

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1896 three-story red-brick Italianate Hotel Love with 1909 west addition giving L-shaped facade; original 125x48 ft, addition 50x27 ft; shed-roofed second-story wood balcony with spindled columns/frieze/railing across original front, machicolated/corbelled brick parapet, segmental-arched windows, five bays front upper floors, east elevation twelve bays with pilasters and tower-like corner/midpoint caps, stone sills/cornice/coping. Photos 1-2 viewed.

## Match decision

Chosen GERS `85734b38-1b25-4c83-8a4f-59d0e3f01964` v1, score 20.1, dist 19.9 m,
area 759.3 m², sources OpenStreetMap. Chosen 759.3 m2 L-shaped OSM footprint (19.9 m, score 20.1) over nearer 280-327 m2 N-S strip fragments (15-16 m): nomination original+addition = ~682 m2 in L plan, which only this candidate approximates; strips are building parts. Footprint likely merged/oversize by ~11%, identity_held.
Anchor = footprint ring vertex-mean (-97.36140726666667, 35.01184438666667), never the NRHP point
(-97.36163310699999, 35.01222364100005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.8×47.48 m frame on footprint axes (u at -3.52°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

5. Judge fix (stage 5): balcony columns now deck-to-shed-roof with spindled frieze and denser railing; east elevation 10→12 documented bays. Merged L footprint unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 11.0 m / total 12.1 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — mcclain/95001407 (independent judge, ok2-0/1 tranche)

Scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: second-story balcony structure is wrong: columns run ground-to-deck with no spindled frieze/railing rhythm at balcony level, and L footprint is merged/oversize (759 m2 vs ~682 m2)
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Three-story red-brick Italianate massing, five arched front bays, corbelled parapet band, corner/midpoint caps and east arched rhythm (10 modelled vs 12 documented) are present; west addition is simplified to two bays. Regression/detail: arched openings regular; largest silhouette defect is balcony support/railing, signage none invented.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/4/4/4/3 = 3.60
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Balcony deck-to-roof + 12 east bays fixed; scores pass bar but identity_held merged L footprint (759 vs ~682m2) remains.
