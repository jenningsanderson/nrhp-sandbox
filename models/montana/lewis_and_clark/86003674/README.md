---
nrhp_ref: '86003674'
name: null
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: 291c1ad8-7d09-45c3-938e-b463e33a389c
status: finished
publishable: true
held_reason: null
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003674.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003674.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003674
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 86003674 Lincoln Community Hall — tranche E rebuild (HELD)
Status: HELD — "footprint polygon cannot contain octagon+vestibule+rear addition; needs footprint split/rematch in latest Overture". Evidence-form candidate held=true, overtureBuildingId=null; octagon NOT shrunk to fit polygon. Index/models-by-gers untouched.
Evidence: index group/judge (1918 octagonal log hall, 8-sided conical roof, 24ft sides each horizontal sliding window, dull red logs, south gabled vestibule double doors, 1920 rear log addition, east clapboard wing, west shed; candidate de7c1e34-ce3c-4db5-abdd-3cce4c803233 bbox 32.2x21.3m rectangularised blob, no octagon). Old script no docstring.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003674.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003674.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/86003674
Anchor: local (0,0)=octagon centre (nomination form); NO GERS anchor. NRHP point -112.687292,46.955433 locator only.
Stages/improvements: 1 true octagon+conical roof, vestibule/rear/east/west masses -> 2 facet sliding windows, double doors, wing/addition windows -> 3 log courses, white door frame, finial, chimney.
Gaps: addition/wing extents inferred; log chinking as courses; apex height estimated; footprint split/rematch required.


## Stage 6 fix round (2026-12-29) — rematched to 404 Main, candidate for judge
Former candidate de7c1e34 is at 220 Main St (Hap's Hideaway) — wrong
building ~295 m west. True hall 404 Main Street: GERS
291c1ad8-7d09-45c3-938e-b463e33a389c "Lincoln Community Center" (OSM
w259087773, latest Overture 2026-12-16.0, 515 m2, bbox 21.1x30.9 m)
contains the 404 Main address point; place point (-112.683460,46.955157)
at its south edge. Polygon south part is the octagon itself (flats
~19.8 m vs nomination 24 ft sides = 17.7 m flats; polygon = size truth,
~12% eave/merge oversize labelled), north rectangle = 1920 rear log
addition + east clapboard wing merged. Rebuilt: octagon + 8-sided
conical roof, south vestibule/double doors inside polygon flat, sliding
windows per facet, log courses, rear addition + east wing in north
rectangle. Sculpt origin = footprint centroid (-112.683459,46.955358).
Nomination text + photos read/viewed. Held pending independent judge;
index/models-by-gers untouched.

## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items: dull-red log wall baseColorFactor applied (was beige); east
pale-clapboard wing differentiated from rear log addition (dense clapboard
courses + corner boards east; red log courses on rear addition N/E faces);
south vestibule widened/raised and recessed clear of the conical eave
(eave overhang reduced 1.04->1.01, vestibule gable to 5.0), steps inside
polygon; facet sliding windows given head/sill trim so they read. Held
pending independent judge; index/models-by-gers untouched.
`candidate.gltf`=stage7, iteration 7 rendered.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: south vestibule crushed under conical eave; rear-addition
roof patchy red/brown triangles; facet windows shard-like. Stage 8:
vestibule widened to x[-4.4,2.2], raised eave 3.7 / gable 5.5, white
frame posts + pediment band + wider double door, still inside the
polygon south flat; rear log addition and east clapboard wing roofs
re-skinned as single roof-material gables with ridge caps covering the
patchy triangles; trim junction band at y=3.9 decomposes octagon
(south) from rear addition + east wing (north rectangle); facet
sliding windows given mullions and deeper sills. Octagon flats vs
nomination 24 ft sides remains labelled polygon oversize.
`candidate.gltf`=stage8, iteration 8 two-panel standard+opposite.
Held pending independent judge; JUDGE.md, index.yaml, models-by-gers
untouched.

## Judge reviews

# JUDGE 86003674 Lincoln Community Hall — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 1, mean 3.2
- Largest discrepancy: True octagon + conical roof + vestibule/additions are strong evidence-form, but candidate polygon cannot contain octagon+vestibule+rear addition and has no octagon; east clapboard wing read blank.
- Judge fix: Stage 4 form-only: east-wing clapboard courses + restated windows, vestibule trim. Rendered iteration 4 (judge). Octagon NOT shrunk to fit polygon.
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 3.5, features 4, materials 4, footprintFit 1, mean 3.3
- Verdict: HELD
- Reason: FootprintFit=1.0 <3. Held evidence-form; needs footprint split/rematch in latest Overture.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 8536963331181546d74b8a35e25e13abf4a2402f11b99f0f409c358ef3afc7a7.
Rematch VERIFIED: 291c1ad8-7d09-45c3-938e-b463e33a389c 'Lincoln Community Center' (OSM w259087773, 515 m2, bbox 21.1x30.9 m, centroid -112.683459,46.955358) contains the 404 Main Street address point; 'Lincoln Community Hall' place point at its south edge. Former de7c1e34 at 220 Main was the wrong building. Model bounds match polygon (0.7 m south steps excess only); octagon flats 19.8 m vs nomination 17.7 m is labelled polygon oversize.
Scores F/M/O/D: 4.0 / 3.5 / 3.0 / 2.5 = 3.25
Why not pass: octagon + 8-sided conical roof + north additions are recognisable and correctly sited, but candidate renders beige, not dull-red logs (wall material has no baseColorFactor; only dark log-course stripes carry the log read), south vestibule is crushed under the conical eave and barely reads, and rear log addition vs east clapboard wing are indistinguishable beige gable blocks with a notch against the octagon. Facet sliding windows mostly shard/hide in render.
Largest fix: apply dull-red log wall baseColorFactor and differentiate east clapboard wing, enlarge/clarify south vestibule read; re-render + re-judge.
**FAIL / HOLD (rematch correct and strong; material below bar)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed iteration 7 + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 dad2607c42b24046e9f9028ca203fb80cfa5d1e82694e7027c3028923cfed8f4.

Scores F/M/O/D: 4.0 / 3.5 / 3.0 / 3.0 = 3.375

Dull-red log baseColorFactor and pale clapboard east wing now clearly differentiated, octagon+conical roof correctly sited on 291c1ad8. South vestibule still crushed under conical eave and barely reads; facet sliding windows sparse/shard-like in render; rear addition roof shows patchy red/brown triangles that read as defects.

Largest remaining fix: Enlarge/clarify south vestibule read; clean rear-addition roof material patches; facet window trim at scale.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from iteration 8 (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `2a392f787874fd3a9d69c60f65b5fc216a1711c786fef1d841488a8ab8c1e3de`
- Scores: massingRoof 4.0, openingsBays 3.0, features 3.0, materials 3.5, footprintFit 4.0, mean 3.50
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **PASS**
- Largest discrepancy: Octagon + 8-sided conical roof identity is unmistakable and correctly sited, dull-red log vs pale clapboard east wing differentiate, and rear roofs are now clean single-material gables. South vestibule still reads small under the conical eave and facet sliding windows are sparse — features/openings at bar, not above it — but no category falls below bar.
- Impossible / missing evidence: Octagon flats vs nomination 24 ft sides labelled polygon oversize (~12% eave/merge); addition/wing extents inferred.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86003674 — Lincoln Community Hall (Lincoln)**

Verdict: publishable (pending separate reviewer/judge)
Match: matched-assumptive-footprint-mismatch, score 30.0, tier B, assumptive=True, GERS `de7c1e34-ce3c-4db5-abdd-3cce4c803233`, 13.1 m.

Source: NPS nomination Text + Photos PDFs, cache-first sequential (see groupA.json materials). Section 7/description read and photos viewed before sculpting.

Evidence: 1918 octagonal log hall, 8-sided conical roof, 24 ft sides each with horizontal sliding window, dull red logs, south gabled vestibule double doors, 1920 rear log addition, east clapboard wing, west shed.

Match evidence:
- MT 200 south side, entrance south; nearest candidate, bbox 32.2x21.3 m area 541 m2, height 4.20 m
- Total extent fits octagon (17.6 m across flats from 24 ft sides) + east wing + rear addition
- MISMATCH: candidate polygon is rectangularised/merged blob with no octagon; form from nomination/photos rooted in candidate extent/orientation

Model: bespoke `pipeline/manual/86003674.py` (shared primitives `_lewis_clark_a_builder.py`, adapted from Oregon builder pattern; geometry decisions in the per-ref script; no generator, no Overpass).
File: `models/montana/lewis_and_clark/models-by-gers/de7c1e34-ce3c-4db5-abdd-3cce4c803233.gltf` (64946 bytes, 404 tris, sha256 21fb4189456f…).

Iterations (2): render1: conical roof read as hip blob, apex too low render2: apex 11.3 m, alternating facet shading, larger south vestibule
Renders: render1, render2.

Gaps:
- Footprint polygon does not contain octagon -- coordinator/judge should decide if mismatch demotes to held
- Addition extents inferred within candidate bbox; log chinking simplified to courses
- Candidates are cached 2026-11-18 queue geometry; GERS identity/geometry NOT re-verified against latest Overture 2026-12-16.0 (STAC) in this run.

### Judge (separate, 2026-12-28) — DEMOTED TO HELD
Scores 3.5/3/3.5/3.5/1 -> 3.5/3.5/3.5/3.5/1. Form is nomination-true (octagon, conical roof, log courses; white vestibule door frame added, render3) but footprint fit fails: candidate polygon has no octagon, a 24-ft-side octagon is 17.7 m across flats leaving <3.7 m of the 21.3 m polygon depth for vestibule + rear addition, and modelled octagon walls overhang the polygon. Shrinking the octagon to fit would contradict the nomination. Model moved to `conflation/lewis-clark-test/held/86003674.gltf` (held=true, overtureBuildingId=null), publishable GERS file removed. Needs footprint split/rematch. Final: **held**.
