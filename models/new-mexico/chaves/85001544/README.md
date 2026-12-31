---
nrhp_ref: '85001544'
name: Massey, Louise, House
state: new-mexico
county: chaves
city: Roswell
address: 209 W. Alameda St.
gers_id: c8b44b1b-cc9e-40e3-8c50-a166b6a40ad2
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.52548309999999
lat: 33.39909316666667
eave_height_m: 3.7
total_height_m: 7.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001544.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001544.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001544
sculpt: sculpt.py
anchor:
  lon: -104.52548309999999
  lat: 33.39909316666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005b21510da0215ac0cfa9bfb91ab34040b3637ec9a1215ac016702aad1ab34040d1aa3bbba1215ac02bab443415b340404d81cccea2215ac0efeeb72c15b340402a070ec3a2215ac0f200608610b3404055ee4ff39f215ac0e6f6819a10b340405b21510da0215ac0cfa9bfb91ab34040
  bbox:
  - -104.525562
  - 33.3989418
  - -104.5253876
  - 33.3992531
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001544 — Massey, Louise, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (looking north). Louise Massey House c.1925 Gable-with-Box, wood frame stucco, front gable partially obscured by porch roof, original chimney/fireplace, fence/porch cover/brick flower bed added 1950s. Photo: wide one-story house, side-gable main roof + front gable, full porch, chimney left, garage right rear.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `c8b44b1b-cc9e-40e3-8c50-a166b6a40ad2` v4, score 27.6, dist 12.4 m,
area 429.3 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 429m2 L-shaped footprint 12.4m north of point; nomination bounds property south by W. Alameda St (house north side, front south, photo looking north) — road evidence rejects 90m2 candidate south of street. Footprint oversize/merged with rear structures; model house in southern part, offset south in frame. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.52548309999999, 33.39909316666667), never the NRHP point
(-104.52534188699997, 33.39882863400004).

## Model / stages / palette / heights

1. Massing: one-story stucco gable-box, side-gable roof + front cross gable.
2. Openings/features: porch door/windows front, side windows.
3. Refinement: porch cover/posts, chimney, flower-bed/fence hint omitted as landscape.

Heights eave 3.7 m / total 6.6 m: One story + gables from Section 7/photo.
Gaps/inference: Rear merged trace not modelled; window count from photo.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 429 m2 L-shaped trace is oversize/merged with rear structures; house modelled offset in southern part, anchor unverified

Stage-5 changes: front gable widened/raised so it reads over the porch roof, with gable window; porch beam and stouter columns; larger dark-sash windows (merged rear trace unchanged, flagged). FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Front gable rebuilt as a proud gabled wall plane rising over the porch roof with a larger gable sash, so it no longer reads as a weak triangular inset; merged rear structures split off as a lower muted rear addition and the stucco core with its side-gable roof reads first. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85001544 Massey, Louise, House (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85001544-render.png`, 4 azimuths; stage-2 render `85001544-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: 429 m2 L-shaped trace is oversize/merged with rear structures; house modelled offset in southern part, anchor unverified
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
One-story stucco gable-with-box, side gable plus front gable and porch cover are broadly correct against photo, but front gable is weak, porch/windows sparse, and merged rear trace makes footprint fit poor.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: chimney present; 1950s fence/flower bed correctly omitted as landscape; stucco texture generic. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photo/Sec.7: front gable widened/raised over porch roof with gable window, porch beam/columns stouter, larger dark sash. Front gable still reads as a weak triangular inset and the 429 m2 L trace remains merged with rear structures.
Re-judge scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Weak front gable; oversize merged rear trace
footprintProblem: merged

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photo/Sec.7: proud front gable over full porch, side-gable stucco core and chimney read, rear structures demoted muted, but dark rear mass still dominates rear azimuths and merged L trace remains.
Re-judge scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged rear trace dominates rear views
footprintProblem: merged
