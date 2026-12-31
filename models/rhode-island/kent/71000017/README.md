---
nrhp_ref: '71000017'
name: Whitmarsh, Col. Micah, House
state: rhode-island
county: Kent
city: East Greenwich
address: 294 Main St.
gers_id: 0164152c-4259-4a95-bb93-adfa9057b745
overture_version: 2
status: held
lon: -71.44975836666667
lat: 41.6598133
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000017
sculpt: sculpt.py
anchor:
  lon: -71.44975836666667
  lat: 41.6598133
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c9f08e42c8dc51c076c8282a76d444408d8aee0fcadc51c076525f9676d44440fe42345fcadc51c01e8997a773d4444076ad1809c8dc51c072cfa91a73d44440e1bf2fe4c7dc51c04d21a17774d44440a5bbeb6cc8dc51c0fa50589874d44440c9f08e42c8dc51c076c8282a76d44440
  bbox:
  - -71.4498518
  - 41.6597627
  - -71.4497004
  - 41.659869
publishable: false
held_reason: held pending review
review_status: sculptor only, awaiting independent judge; no score claimed
footprint_problem: too-big
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: 40fd07a2-5597-47f6-ab40-8f8f173d5d28
  judge_agent: 1b6e5026-c6a8-4a8b-86ba-ce75e9c07049
  fix_agent: 0767fcac-23d0-4074-92d1-7b6c9f21064e
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000017 — Whitmarsh, Col. Micah, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting
independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1767-71, 2.5-storey brick (Flemish-like bond) on rubble basement, high gambrel roof, no dormers; four slightly irregular bays across west entrance front, three across rear, two widely spaced windows per floor incl. garret on gable ends.
- Two externally flush chimneys centred at each gable end rising through peaks; brick belt course, modest eaves/gable cornices, no window trim; Greek Revival entrance with sidelights/entablature (photo 3).
- Small square one-storey wooden addition at south-east rear corner (rear photo). Photos viewed: rear elevation, SW exterior, entrance detail.

## Match decision

Chosen named candidate 0164152c score 44.9 dist 9.0m area 104.5m2 name-sim 0.56 'Colonel Micah Whitmarsh House' (>=34). Rejected nearer unnamed 804d2ad2 (36.0, 4.0m, 230.6m2) as oversize neighbour to south: name+size+SE-rear ell notch in chosen outline converge on Whitmarsh. Identity: strong (reassignment by name/size).
Chosen GERS 0164152c-4259-4a95-bb93-adfa9057b745 (Overture version 2, score 44.9,
dist 9.0m, area 104.5m2). Anchor = footprint ring vertex-mean
(-71.44975836666667, 41.6598133), never the NRHP point (-71.44981539699995, 41.65969314900008).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m (2 storeys) gambrel break 8.6m ridge 10.6m from 2.5 storeys + high gambrel in photos; Overture height 5.6m/3 floors not used as total.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is plain bands, not modelled text.
5. Stage-5 fix (independent judge mean 3.30, FAIL): both gable ends rebuilt as
pentagon gambrel profiles matching the two roof breaks (garret window now in
the pentagon); Greek Revival entrance sidelights + pilasters added, door
narrowed; brick desaturated to weathered tone; SE wooden ell shrunk
(2.2 m deep, 2.7 m eave, weathered-wood material); chimney caps reduced.
Regression: 4-bay west / 3-bay rear / 2-per-floor ends unchanged, windows
regular rectangles, no added complexity without evidence. Candidate =
rounds/stage-5.gltf, rebuilt `uv run python sculpt.py` exit 0, render.png
stage-5. Awaiting independent re-judge; held/publishable unchanged.

## Judge reviews

# Independent judge — 71000017 Whitmarsh, Col. Micah, House

Final scores: massing 3.0, openings 3.5, features 3.0, materials 3.5, footprint 3.5, mean 3.30
Verdict: FAIL (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Gambrel roof planes and twin flush end chimneys read, and code gives the documented 4-bay west front, 3-bay rear and 2-per-floor gable ends; but the gable ends are single triangles to the ridge, not pentagon gambrel ends, so the silhouette/profile is wrong at both ends and the garret window sits in that triangle.
footprintProblem: none

## Justification
Identity strong: named candidate chosen over nearer oversize neighbour, name+size+ell notch converge. Regression/detail: stage-3 = candidate (hash-checked); windows are regular rectangles in code (bowtie shading is flat-renderer triangulation), no over-complication; chimney caps read oversized in render.
Judged independently from README/sculpt.py, cache-kent-3 nomination text/photos, and judge-render.png rendered from candidate.gltf for this review; sculptor render.png also compared where it shows the candidate.

## Fixes
Rebuild both gable ends as pentagon gambrel profiles matching the two roof breaks; add entrance sidelights/pilasters (only an entablature box now); desaturate brick toward the weathered tone in photos; shrink/verify the SE rear ell against the rear photo.

## Re-judge (stage-5) — independent

Final scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.5, mean 3.50
Verdict: PASS (pass bar: mean >= 3.5, no category < 3, footprint >= 3)
Largest discrepancy: Pentagon gambrel ends, sidelights/pilasters and desaturated brick fix the stage-3 faults, but the SE wooden ell renders as a near-black roof-material box obscuring the rear elevation (photo: weathered clapboard ell), and chimney caps still read oversized.
footprintProblem: none

Regression: candidate = rounds/stage-5.gltf (md5 match, differs from stage-3); 4-bay west/3-bay rear/2-per-floor ends unchanged, windows regular rectangles (bowtie is renderer triangulation); duplicate garret-window call in code is a minor z-fight risk, no silhouette regression. Detail: no dormers/spire invented; twin flush end chimneys correct.
Judged independently from prior JUDGE/README/sculpt.py, cache-kent-3 nomination text/photos (sheet viewed), and judge-render-stage5.png rendered from candidate.gltf for this re-judge; candidate hash-checked against rounds/stage-5.gltf.
