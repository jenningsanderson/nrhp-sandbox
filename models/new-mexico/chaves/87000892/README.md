---
nrhp_ref: '87000892'
name: Chaves County Courthouse
state: new-mexico
county: chaves
city: Roswell
address: 400 Blk. Main St.
gers_id: f9e69de9-3f51-44e8-9fca-16565a34b181
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.52170529130434
lat: 33.39696792826087
eave_height_m: 11.0
total_height_m: 23.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000892.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000892.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000892
sculpt: sculpt.py
anchor:
  lon: -104.52170529130434
  lat: 33.39696792826087
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002f0000005797530262215ac0f68480d7c2b240406f0d6c9560215ac0730289dcc2b24040998c199760215ac0199de227c4b2404094d519845e215ac0bf99982ec4b2404047f3b6885e215ac0db5e1ca6c7b24040609a7d795c215ac0171ba9adc7b24040a777f17e5c215ac0748703d7cbb2404053cf82505e215ac0cd8a4dd0cbb24040d04c8b555e215ac0c5bb6df0cfb24040e19a3bfa5f215ac0b37e8eeacfb2404040ba7dfb5f215ac05a619fa5d0b24040e7feea715f215ac0cbd4c9bed0b24040c3561a425f215ac094fd4eeed2b240401195a1855f215ac04cbbe2f3d4b2404052f75c0160215ac0da75cafed4b24040e7b6330260215ac0aba97697d5b24040e860472d5e215ac0a5a487a1d5b2404053b8793e5e215ac0b8ae9811deb240404a84a16964215ac04d405deeddb240403e4cb15964215ac0fe5f1a2bd6b24040b44b659b65215ac057636424d6b24040136ba79c65215ac0d4c6c7ddd6b24040b4aa251d65215ac092054ce0d6b24040c6e7042365215ac09ce9149adab24040dc5c46fb69215ac013341c85dab24040293fa9f669215ac015408c6bd7b24040d62ce11a69215ac0683ee76ed7b24040832e861769215ac0d470db08d5b24040dc0022b369215ac016325706d5b24040bea25baf69215ac023b836f9d2b240409423aead69215ac0542e9e8bd0b24040a7913b1169215ac0126d228ed0b240401ef34b0e69215ac0fcee0c09ceb240404d744ccc69215ac03db08806ceb240408e35c8c969215ac062eeff88cbb240406783a7eb64215ac044a74297cbb24040f02197ee64215ac0c08ea449ceb2404055151a8865215ac0960ff747ceb24040ead4f08865215ac019a65b1bcfb240400895134864215ac06ca4b61ecfb2404020d7e14364215ac0d4a9e111cbb2404020f1868f63215ac0fd288f13cbb24040f771d98d63215ac02ee175a2c9b2404032e6ae2564215ac00462c8a0c9b24040b568a62064215ac07d76c075c5b24040aa95ae0562215ac0b9324d7dc5b240405797530262215ac0f68480d7c2b24040
  bbox:
  - -104.5220936
  - 33.3965711
  - -104.5212692
  - 33.397402
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000892 — Chaves County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (west elevation partial). Chaves County Courthouse Beaux-Arts yellow brick, two stories + raised basement, large green-tiled central dome, Shelbyville square Main St, main west facade symmetrical five parts central entry vestibule recessed bays projecting corner wings, denticulated cornice, basement horizontal brick bands, recessed entry two-story Ionic columns, two-leaf glazed door seven-light transom, arched first windows garland/shield relief, paired/triplet 4/1 second windows, attic windows, parapet balustrade corners. Jail SE + rear additions connected (not modelled as historic block).

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `f9e69de9-3f51-44e8-9fca-16565a34b181` v1, score 114.0, dist 0.0 m,
area 4287.1 m², sources OpenStreetMap.
Score 114.0 point-in-footprint, 4287m2 named Chavez County Courthouse — identity certain, footprint merged courthouse+jail+additions (99x90m). Model historic courthouse block in western part of trace, offset west in frame; dome centre west of anchor. Anchor verified by name+point-in, model offset flagged.
Anchor = footprint ring vertex-mean (-104.52170529130434, 33.39696792826087), never the NRHP point
(-104.52180325399996, 33.39701112500006).

## Model / stages / palette / heights

1. Massing: yellow-brick courthouse block, corner wings, central green dome drum.
2. Openings/features: five-part west facade arched/paired windows, columned recessed entry.
3. Refinement: denticulated cornice, garland bands, parapet balustrade, broad stairs.

Heights eave 11.0 m / total 22.6 m: Two stories+basement+attic, dome to ~21m from Section 7/photo; Overture height 11.2m approx eave.
Gaps/inference: Jail/rear additions excluded; dome profile simplified cone/drum.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 4287 m2 footprint merges courthouse+jail+rear additions; model offset in trace and green dome is a small cone/umbrella versus the large tiled dome in photo

Stage-5 changes: green dome rebuilt at photo scale: wide drum with windows, stacked tiled profile and lantern (was a small cone/umbrella), total 21.0 to 22.6 m; wider arched/paired windows, dark sash; entry podium, denticulated cornice and parapet balustrade; rear elevation fenestrated. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Dome rebuilt with a bell profile (drum, cornice ring, three stepped tile slopes to the lantern, total 22.6 to 23.0 m) instead of a single cone; the merged jail/rear additions modelled as a lower muted rear block so the Beaux-Arts courthouse block and dome read first; attic window row added under the cornice. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 87000892 Chaves County Courthouse (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`87000892-render.png`, 4 azimuths; stage-2 render `87000892-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 2.5/3/3/4/2 = 2.90
Verdict: HELD
Largest discrepancy: 4287 m2 footprint merges courthouse+jail+rear additions; model offset in trace and green dome is a small cone/umbrella versus the large tiled dome in photo
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Yellow-brick Beaux-Arts block, five-part west facade, columned entry and green dome are gestured at, but proportions are a long low slab, dome drum/profile/scale are wrong, windows are pale narrow slots versus arched first-floor and paired/triplet second-floor openings, and denticulated cornice/balustrade do not read.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: garland/shield relief, attic windows, raised basement brick bands and broad stairs crude; jail/additions excluded but footprint problem remains merged/offset. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: green dome rebuilt larger with drum windows, wider arched/paired windows, entry podium, cornice/balustrade and fenestrated rear. Dome profile still conical/umbrella-like vs the tall tiled dome and the 4287 m2 trace merges courthouse+jail+additions.
Re-judge scores: 3/3.5/3.5/4/2 = 3.20
Verdict: HELD
Largest discrepancy: Conical dome profile; merged courthouse+jail footprint
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: green dome now bell-profiled with drum/lantern, entry columns and attic row, rear block demoted, but dome squat/wide, roof a tan slab, windows sparse and courthouse+jail trace merged.
Re-judge scores: 3/3/3.5/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: Squat dome, sparse windows; merged courthouse+jail trace
footprintProblem: merged
