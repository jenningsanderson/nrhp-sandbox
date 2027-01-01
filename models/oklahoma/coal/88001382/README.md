---
nrhp_ref: '88001382'
name: Coalgate School Gymnasium--Auditorium
state: oklahoma
county: coal
city: Coalgate
address: Fox and Frey Sts.
gers_id: 61fabcfa-98fd-4aa1-a44b-f9d804d5d328
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity_held: size-convergence reassignment to 691m2 candidate
  13.7m (nearest fragments 169/295m2 rejected as split footprint); footprint larger
  than 91x59ft gym, gym modelled at nomination dims within it; awaiting judge'
lon: -96.22041331
lat: 34.53387651
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001382
sculpt: sculpt.py
anchor:
  lon: -96.22041331
  lat: 34.53387651
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000005fe34405180e58c0a2f19fc95944414015af0d701c0e58c060cec7105b44414098d244e91c0e58c0ebc37aa356444140c870862c1c0e58c08c5f1d6c564441402d3993db1b0e58c0456ba05456444140b678c25c1c0e58c02a087998514441406a46abff180e58c0e9047e9e504441405fe34405180e58c0a2f19fc959444140
  bbox:
  - -96.2205146
  - 34.5337103
  - -96.2202161
  - 34.5340291
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.6, verdict HELD); ships with quality
    noted, iteration continues; identity_held: size-convergence reassignment to 691m2
    candidate 13.7m (nearest fragments 169/295m2 rejected as split footprint); footprint
    larger than 91x59ft gym, gym modelled at nomination dims within it; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001382 — Coalgate School Gymnasium--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: identity_held: size-convergence reassignment to 691m2 candidate 13.7m (nearest fragments 169/295m2 rejected as split footprint); footprint larger than 91x59ft gym, gym modelled at nomination dims within it; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1936 Coalgate School Gymnasium-Auditorium: single-story rectangular 91x59ft rusticated roughly-coursed native sandstone, gabled composition-shingle roof, entryways recessed behind arched parapet facades, pilasters front/rear, reduced window openings, lean-to metal addition NW corner. Photos: west front long elevation, central arched entry projection, 6 tall windows, chimney at north gable end, rear NE view gable end with paired windows.

## Match decision

Chosen GERS `61fabcfa-98fd-4aa1-a44b-f9d804d5d328` v2, score 26.3, dist 13.7 m,
area 691.1 m², sources OpenStreetMap, Microsoft ML Buildings. candidates are split fragments (169/295/68m2) + 691.1m2 at 13.7m score 26.3; nomination area 499m2, so 691 candidate is gym+attached school mass (merged/too-big), chosen by size convergence over fragments, identity_held.
Anchor = footprint ring vertex-mean (-96.22041331, 34.53387651), never the NRHP point
(-96.22062860799997, 34.53372194100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-9,9] v[-13.85,13.85] m, u at 8.9°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): arched entry-parapet trim, sloped lean-to metal roof, reduced-opening infill panels. Merged footprint unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 5.2 m / total 8.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — coal/88001382 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: merged 691 m2 footprint (gym plus attached school mass) vs nomination 91x59 ft / 499 m2; gym modelled at nomination dims inside it
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Single-story rusticated sandstone gym, gabled shingle roof, central arched entry projection with parapet, six tall west windows, pilasters, north gable chimney and NW lean-to match photos. Regression/detail: openings regular; chimney/entry silhouette correct, footprint extent/anchor is the defect.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Arched entry trim/lean-to/infill improved; merged 691m2 footprint vs 499m2 gym unchanged.
