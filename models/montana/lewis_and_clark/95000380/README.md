---
nrhp_ref: '95000380'
name: Power, C. B., Bungalow
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: c21c2542-f651-406c-87c6-4a6ff2d6646a
status: held
publishable: false
held_reason: 'main-house-only of 5-building complex (complexPartial), identity plausible-by-elimination; round-8 independent judge mean 3.30, footprintFit 2.5, HELD; not in county index census'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000380
quality:
  verdict: held
  score: 3.30
  held_reason: 'main-house-only of 5-building complex (complexPartial), identity plausible-by-elimination; round-8 independent judge mean 3.30, footprintFit 2.5, HELD; not in county index census'
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 95000380 Power, C. B., Bungalow — tranche E rebuild (HELD)
Status: HELD — 5-building complex, only 2 cached footprints within 350m, neither identifiable as main bungalow vs library/garage. Main-bungalow-only evidence-form candidate held=true, overtureBuildingId=null; other 4 buildings+barn unmodelled. Index/models-by-gers untouched.
Evidence: old docstring (clipped gable extended eaves, east 2 shed dormers, 2 tall stone chimneys, recessed entrance stone piers/log purlins/knee braces, south sun porch, cedar logs chinked, 6/1 windows, west pergola/shed dormer/third chimney, south balcony/French doors, stone foundation).
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000380.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000380.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/95000380
Anchor: local (0,0)=estimated main-house centre, east=+x; NO GERS anchor. NRHP point -112.065027,47.047111 locator only.
Stages/improvements: 1 clipped-gable log massing, entrance/sun porch -> 2 openings, dormers, stone piers, balcony, pergola -> 3 stone chimneys, log courses, knee braces, balcony rail, steps.
Gaps: plan/heights estimated (no dims in text); complex buildings unmodelled; footprint identification required.

## Round 6 (fix loop, stage 6 — sculptor, not judge)
REMATCHED/COMPLEX-IDENTIFIED (supersedes HELD above): latest Overture 2026-12-16.0 via STAC/range-read (no Overpass): only 2 footprints within 1.2km. Nomination UTM boundary A-E is NAD27 — converted (EPSG:26712->32612) both footprints fall inside it (as WGS84 they fall 84-197m outside, explaining prior confusion). Main house = larger north footprint c21c2542-f651-406c-87c6-4a6ff2d6646a (ML, 138m2, min-rect 10.2x14.6m, h3.42) at Bungalow Drive terminus (-112.067573,47.046300), east facade to road approach; south 649cbaa2 (68m2, ~123m SE, service spur) = outbuilding (library/garage, not distinguished), other 4 complex buildings still absent from Overture (trees/small). Anchor centroid -112.068161,47.046584, phi -31deg (long axis NNW-SSE), main block scaled 11x22est->9.7x15.0m; entrance/sun porches + pergola project beyond ML polygon (real features, labelled). Held=false in candidate extras. Stage6: north gable band+windows, entrance globe lights, pergola cross beams, sun-porch side glazing, wall baseColorFactor. `candidate.gltf`=stage6; iteration 6 two-panel standard+opposite (east front/pergola west verifiable). Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items: chimneys rescaled (w 1.05->0.8) and relocated clear of dormers
(east pair to gable ends, west clear of shed dormer), stone-grey material
(was oversized white slabs spearing dormer roofs); south sun porch rebuilt
as log mass with glazed panels S+E+W (was solid dark block); south balcony
given pale rail, posts and glazed French doors; east fenestration given
lintels + shutters; chink courses reduced/less regular. Extras now carry
overtureBuildingId=c21c2542 and complexPartial=true (main house only, other
4 complex buildings unmodelled); held=true restored pending independent
judge (held=false was premature). Index/models-by-gers untouched.
`candidate.gltf`=stage7, iteration 7 two-panel standard+opposite.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: pergola/balcony read thin in opposite panel; main-house-
only of 5-building complex, porches/pergola project beyond ML polygon,
identity plausible-by-elimination. Stage 8 strengthens form only:
pergola square log posts, outer double beam, 16 rafters and knee
braces; balcony deep deck edge, thick rail/posts and framed French
doors; sun-porch roof edge trim and entrance pier caps for material
separation. Footprint decomposition is explicit in candidate extras:
main house scaled 9.7x15.0 m on ML polygon c21c2542, entrance/sun
porch/pergola projections beyond the polygon labelled, other 4 complex
buildings unmodelled (`complexPartial=true`, held=true retained — no
promotion label dropped). `candidate.gltf`=stage8, iteration 8
two-panel standard+opposite. Held pending independent judge; JUDGE.md,
index.yaml, models-by-gers untouched.

## Judge reviews

# JUDGE 95000380 Power, C. B., Bungalow — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 4, materials 3, footprintFit 1.5, mean 3.0
- Largest discrepancy: Main-bungalow form strong (clipped gable, dormers, stone chimneys, pergola/balcony) but 5-building complex with neither cached footprint identifiable as main house; south sun porch read as solid dark block; other 4 buildings unmodelled.
- Judge fix: Stage 4 form-only: sun-porch glazing mullions/sill/head trim. Rendered iteration 4 (judge). Complex/siting unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 1.5, mean 3.1
- Verdict: HELD
- Reason: FootprintFit=1.5 <3. Held evidence-form (main house only); needs footprint identification within complex.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 2d061cb6dcab4ab722e0bfae9eff5734de7ae55a1486e2d5c989cae16042e747.
Rematch PLAUSIBLE, verified by elimination: c21c2542-f651-406c-87c6-4a6ff2d6646a (ML, 138 m2, centroid -112.068161,47.046584) is the larger of only 2 footprints within ~1.2 km (south 649cbaa2 68 m2 at ~118 m; next footprint ~1.49 km away). NAD27 boundary conversion itself was not re-derived by judge. Model bounds exceed ML polygon bounds 2.1 m south / 1.8 m north (sun porch/pergola/porch projections, labelled). Candidate extras omit overtureBuildingId despite held=false; other 4 complex buildings remain unmodelled, so any promotion must label main-house-only/complex-partial.
Scores F/M/O/D: 3.0 / 3.5 / 3.0 / 3.0 = 3.125
Why not pass: clipped-gable log massing, shed dormers, stone piers/chimneys, entrance and west pergola read, but chimneys are oversized white slabs (one spearing a dormer roof), south sun porch reads as a solid dark block, south balcony/French doors do not read, east fenestration is sparse/shard-like in render, and white chink stripes are over-regular. Mean below bar even though no category is.
Largest fix: rescale chimneys/dormer relationship, glaze/read sun porch + south balcony, add overtureBuildingId + complex-partial label; re-render + re-judge.
**FAIL / HOLD (identity plausible; mean below bar, metadata incomplete)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed iteration 7 + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 d753f6ab66948932de34b34ff91d3d6d66da628a63c66964c444c84d41f53e64.

Scores F/M/O/D: 3.0 / 3.5 / 3.0 / 3.5 = 3.250

Chimneys rescaled/stone-grey and clear of dormers, south sun porch glazed log mass, balcony rail/French doors and east lintels/shutters read; extras now carry overtureBuildingId c21c2542 + complexPartial=true, held=true. Still main-house-only of 5-building complex, porches/pergola project beyond ML polygon, pergola/balcony read thin in opposite panel, identity plausible-by-elimination not proven.

Largest remaining fix: Label complex-partial on any promotion; strengthen pergola/balcony read.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from iteration 8 (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `c865a49be29ea936042e264c4203c81e0547ffd3a38e63f89db7dc6fa5368a15`
- Scores: massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 2.5, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Log bungalow form is strong — clipped/hipped roof, shed dormers, stone chimneys, sun porch, entrance piers and now-substantial pergola all read — but this is main-house-only of a 5-building complex, porches/pergola project beyond the ML polygon, and identity is plausible-by-elimination, not proven.
- Impossible / missing evidence: complexPartial=true / held=true retained in candidate extras; other 4 complex buildings unmodelled. FootprintFit below bar regardless of mean; label complex-partial on any promotion.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95000380 — C. B. Power Bungalow, Wolf Creek**

Verdict: HELD / unmatched — held model only
Source: NPS nomination Text+Photos PDFs fetched cache-miss sequential 2026-12-28, Section 7 read, photos viewed (library, garage, ice house, bungalow SE/south/east)
Evidence: 5-building contributing complex; main bungalow rectangular, extended clipped gable, cedar log walls, east shed dormers + 2 tall stone chimneys, recessed entry porch on flared stone piers, SE sun porch, south balcony under gable with French doors, west pergola + third chimney, stone foundation
Footprint identity: queue candidate 649cbaa2-6f7f-42a4-a835-ee4ab5008706 (228.7 m SW, 67 m2) and c21c2542 (234.9 m SW, 137 m2) are the only cached footprints within 350 m of the circumscribed-polygon point; neither is identifiable as main bungalow vs library/garage and main house in photos is larger. Not forced.
Model: held, main house only, plan 11x22 m and heights (eave 4.3, ridge 7.4, chimneys 8.08) estimated from photos/text (no dims in nomination). Bespoke pipeline/manual/95000380.py.
Iterations: 2. Render1 (SE, cf SE-corner photo): chimneys tower-like, sun porch too dark. Render2: chimneys reduced, sun-porch glazing inverted to light screen. Judge: massing/features recognisable; footprint fit FAIL by design.
Gaps: other 4 contributing buildings not modelled; plan/height estimates; needs latest-Overture/satellite identification of complex buildings before any GERS assignment.
Files: pipeline/manual/95000380.py; conflation/lewis-clark-test/held/95000380.gltf; render1; render2; this file.

### Judge (separate, 2026-12-28)
**Held confirmed.** 5-building complex unidentifiable from 2 cached footprints within 350 m; main-house-only held model. Note extras overtureBuildingId=''.
