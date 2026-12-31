---
nrhp_ref: '85003639'
name: Milne--Bush Ranch
state: new-mexico
county: chaves
city: Roswell
address: Rt. 1
gers_id: 5346ccae-d76d-46bb-b73a-fa6c3b92e8a2
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.49923481666667
lat: 33.43852246666666
eave_height_m: 3.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003639.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003639.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003639
sculpt: sculpt.py
anchor:
  lon: -104.49923481666667
  lat: 33.43852246666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bf524c94f31f5ac071e481c822b840405f47776bf41f5ac006d26aed22b84040e20e8a9cf41f5ac01f20a9cf1fb84040840f255af21f5ac085d1ac6c1fb84040fb422333f21f5ac0f5520ceb21b84040efedf19df31f5ac0fab31f2922b84040bf524c94f31f5ac071e481c822b84040
  bbox:
  - -104.4993049
  - 33.438459
  - -104.4991577
  - 33.4385659
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003639 — Milne--Bush Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (south/west elevations). Milne-Bush Ranch house+barn 200ft apart; house adobe one story irregular plan, oldest one-room pre-1884, U-shaped adobe additions c.1884, 1920s rooms, flat dirt roofs covered before 1922 by hipped roof, corner fireplaces, 6/6 window, east arched cistern wall glassed. Barn separate (not modelled). Photo: white stucco hip roof, few small windows, arched opening right.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `5346ccae-d76d-46bb-b73a-fa6c3b92e8a2` v1, score 34.6, dist 5.4 m,
area 118.3 m², sources OpenStreetMap.
Score 34.6 (>=34), 118m2 OSM footprint 5.4m from point; fragment of irregular house (barn/additions outside trace). Anchor unverified.
Anchor = footprint ring vertex-mean (-104.49923481666667, 33.43852246666666), never the NRHP point
(-104.49919824799997, 33.43859256600007).

## Model / stages / palette / heights

1. Massing: one-story stucco adobe block, hipped roof, east arched wing.
2. Openings/features: small 6/6 windows, door, glassed arches east.
3. Refinement: corner fireplace chimneys, eave band.

Heights eave 3.6 m / total 5.8 m: One story + hipped roof over adobe from Section 7/photo.
Gaps/inference: Irregular U-plan simplified; barn excluded.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): 118 m2 trace is a fragment of the irregular/U-shaped adobe house; plan simplified to a rectangle

Stage-5 changes: irregular evolved plan articulated with a projecting corner room; east glassed arched cistern wall enlarged; front sash back on the main-block wall; chimneys reduced to corner-fireplace scale; thick adobe base; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'too-small' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Stage 6 fix (awaiting re-judge)

Irregular evolved U-plan articulated beyond the fragment trace: a lower muted rear adobe arm and the glassed cistern wing demoted, courtyard notch between them, while the hipped main block and projecting corner room read first at full height. FOOTPRINTS/anchor/GERS unchanged; additions in merged/fragment traces demoted (lower, inset and/or muted) so the historic block reads first. Every material now carries an explicit baseColorFactor (wall colour applied over a light texture pattern). Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-6.gltf`. No stage-6 scores or verdict claimed.

## Judge reviews

# Independent judge — 85003639 Milne--Bush Ranch (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85003639-render.png`, 4 azimuths; stage-2 render `85003639-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: 118 m2 trace is a fragment of the irregular/U-shaped adobe house; plan simplified to a rectangle
footprintProblem: too-small

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
White stucco one-story hip-roofed adobe massing matches photo generally, but the evolved irregular plan, east arched cistern wall/glassed arches and corner fireplaces are weak, and chimneys are oversize. Barn correctly excluded.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: 6/6 window, thick adobe walls and flat-to-hip roof history not readable. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs photos/Sec.7: projecting corner room, enlarged east glassed arched cistern wall, sash on main-block wall and corner-scale chimneys now present. The 118 m2 trace remains a fragment of the irregular/U-shaped adobe house.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Fragment footprint too small for irregular evolved plan
footprintProblem: too-small

## Re-judge (stage 6)
Candidate=stage-6 hash-checked; render vs photos/Sec.7: hipped main block and projecting corner room read first, glassed arched cistern wing and muted rear arm articulated; 118 m2 fragment still too small for evolved U-plan.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Fragment footprint too small for irregular U-plan
footprintProblem: too-small
