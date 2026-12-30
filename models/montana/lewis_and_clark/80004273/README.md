---
nrhp_ref: '80004273'
name: Silver Creek School
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: null
status: held
publishable: false
held_reason: 'merged footprint fd0040cc split inferred; round-8 independent judge mean 3.30 < 3.5, HELD pending further fix/re-judge; not in county index census'
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004273.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004273.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004273
quality:
  verdict: held
  score: 3.30
  held_reason: 'merged footprint fd0040cc split inferred; round-8 independent judge mean 3.30 < 3.5, HELD pending further fix/re-judge; not in county index census'
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 80004273 Silver Creek School — tranche E rebuild (HELD)
Status: HELD in index — "merged footprint contradicts nomination dimensions; needs latest-Overture/satellite footprint split before any GERS assignment". Candidate is evidence-form only, held=true, overtureBuildingId=null in glTF extras; not sited, index/models-by-gers untouched.
Evidence: index group/judge (1888 brick-veneer school, steep gable front, gabled entry vestibule, diamond gable window, tall side windows, lower north addition 3 windows, belfry gone by 1979 not modelled, rock foundation; original 50x42ft=15.2x12.8m vs candidate fd0040cc-89b5-49c7-bcf9-f1049c358cb9 16.8x10.2m/171m2 merging main+addition; judge photo 3 south windows). Old script no docstring.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004273.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004273.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/80004273
Anchor: local (0,0)=nomination-form main-block centre; NO GERS anchor. NRHP point -112.008305,46.660325 and candidate bbox centre approx -112.008572,46.660088 are locators/rejected siting, explicitly not sculpt origin.
Stages/improvements: 1 nomination-size main+addition+vestibule massing -> 2 door/steps, 3 south + east + addition windows, true diamond gable window -> 3 chimney, vestibule/diamond trim, corner boards, eave trim.
Gaps: main/addition split and front-west orientation inferred; colours dark red-brown from name+B&W; heights estimated; footprint split/rematch still required before any promotion.


## Stage 6 fix round (2026-12-29) — split merged footprint, candidate for judge
Latest Overture 2026-12-16.0 (STAC): fd0040cc-89b5-49c7-bcf9-f1049c358cb9
unchanged, 16.8x10.2 m rectangle containing the 1635 Sierra Road East
address point; the "Little Red Schoolhouse" place point sits on the
southern shelter (e4f48eb8) and was rejected. Satellite imagery (Esri
World Imagery) + front photo + sign text ("east wing and kitchen added in
the 1920s") reorient the split: steep main block WEST with ridge N-S and
gable front SOUTH (vestibule, diamond window, restored belfry), lower
EAST addition with 3 south windows, west side 3 tall + 1 small windows.
Split at imagery roof break inside the merged rectangle; vestibule flush
with polygon south edge. Nomination 50x42 ft contradicts polygon depth
(10.2 m) — polygon taken as size truth, discrepancy labelled. Sculpt
origin = footprint centroid (-112.008566,46.660090). Nomination text +
photos read/viewed this round. Held flag retained pending independent
judge; index/models-by-gers untouched.

## Stage 7 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Judge items: red-brick wall baseColorFactor applied (was beige — WALL never
reached glTF; "Little Red Schoolhouse" material now present); east addition
roof lowered/shrunk vs main block (eave 2.75/ridge 3.6, was 3.1/4.35) with
eave trim; entry vestibule recessed north so steps stay inside the merged
polygon (was ~1.0 m south excess); full-rectangle foundation slab replaced
with split, inset main/addition rock foundations with courses. Restored
belfry labelled current-form (post-1980), not nomination-era, in README and
candidate extras. Main-block compression vs nomination 50x42 ft remains
labelled polygon-truth. Held pending independent judge; index/models-by-gers
untouched. `candidate.gltf`=stage7, iteration 7 rendered.

## Round 8 fix round (2026-12-29, sculptor not judge) — candidate for re-judge
Round-7 judge: east addition hip/gable roof still dominates, nearly
main-block scale; fenestration sparse/shard-like. Stage 8 decomposes the
merged rectangle explicitly: main west block x[-8.4,0.4] vs 1920s east
addition x[0.4,8.4] inset in depth to y ±3.7 (was ±4.3) and lowered to
eave 2.55 / ridge 3.25, with a trim junction band on the x=0.4 imagery
roof-break split line; addition windows re-seated on the inset walls
with sill/head bands; brick courses + window head/sill bands on main
south/west. Nomination 50x42 ft vs polygon depth remains labelled
polygon-truth; belfry remains labelled restored current-form.
`candidate.gltf`=stage8, iteration 8 two-panel standard+opposite.
Held pending independent judge; JUDGE.md, index.yaml, models-by-gers
untouched.

## Judge reviews

# JUDGE 80004273 Silver Creek School — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3.5, features 3, materials 3.5, footprintFit 1.5, mean 3.0
- Largest discrepancy: Form is credible evidence-form (steep gable, vestibule, diamond window, 3 south windows) but candidate footprint is merged and contradicts nomination 50x42 ft main block plus addition; no defensible GERS siting.
- Judge fix: Stage 4 form-only: south window head trim, vestibule trim, north-addition eave line, diamond ring. Rendered iteration 4 (judge). Siting deliberately unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 1.5, mean 3.1
- Verdict: HELD
- Reason: FootprintFit=1.5 <3. Held evidence-form; needs footprint split/rematch before any GERS assignment/promotion.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 3977563e6cc46e4ca1f22495c8a91197c32d41be4508011e5057416edf989487.
Rematch VERIFIED as identity, split inferred: fd0040cc-89b5-49c7-bcf9-f1049c358cb9 (OSM w835951206, 172 m2, 17.0x10.4 m, centroid -112.008566,46.660090) contains the 1635 Sierra Road East address point; 'Little Red Schoolhouse' place point sits on the southern shelter e4f48eb8, correctly rejected. Model bounds exceed polygon 1.0 m south (steps).
Scores F/M/O/D: 3.0 / 3.0 / 3.0 / 2.5 = 2.875
Why not pass: steep south-gable main + vestibule + diamond window + lower east addition read, and window counts are in geometry, but the east addition is nearly as large as the main block and its roof dominates, main-block proportions are badly compressed against the nomination 50x42 ft (polygon depth taken as truth, labelled, still a form cost), and the candidate renders beige, not red brick-veneer (wall material has no baseColorFactor) — the defining 'Little Red Schoolhouse' material is absent. Rock foundation reads as a full-rectangle slab; restored belfry is current-form, not nomination-era, and should stay labelled as such.
Largest fix: apply red-brick wall baseColorFactor, shrink/lower east addition roof read vs main, pull steps inside polygon; re-render + re-judge.
**FAIL / HOLD (identity correct; detail/proportion below bar)**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed iteration 7 + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 535b97ed8498cbeaba934f940becb80570e9603a89ffe5cc6fad4ff1057f1de3.

Scores F/M/O/D: 3.0 / 3.0 / 3.0 / 3.0 = 3.000

Red-brick baseColorFactor present ('Little Red Schoolhouse' identity restored), east addition lowered, steps inside polygon, split foundations. Addition hip roof still dominates foreground and is nearly main-block scale; main proportions remain compressed vs nomination 50x42 ft (polygon-truth, labelled); fenestration sparse/shard-like, belfry current-form label retained.

Largest remaining fix: Further subordinate east addition mass/roof vs steep main block.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from iteration 8 (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `0a389cb69b810124781ce7c0e3f0c974778d209fa432125380d530a67fe9db8d`
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 3.0, mean 3.30
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Steep main gable, restored belfry, diamond window and red-brick identity read, and east addition is now subordinate/inset; still held: addition roof remains large in foreground, entry vestibule is crushed at the gable base, and fenestration is sparse/shard-like on both panels.
- Impossible / missing evidence: Merged rectangle split at imagery roof break; nomination 50x42 ft vs polygon depth labelled polygon-truth; belfry labelled restored current-form. Failure is mean.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80004273 — Silver Creek School (Helena)**

Verdict: publishable (pending separate reviewer/judge)
Match: matched-assumptive, score 26.6, tier B, assumptive=True, GERS `fd0040cc-89b5-49c7-bcf9-f1049c358cb9`, 23.7 m.

Source: NPS nomination Text + Photos PDFs, cache-first sequential (see groupA.json materials). Section 7/description read and photos viewed before sculpting.

Evidence: 1888 brick-veneer school, steep gable front, gabled entry vestibule, diamond gable window, 4 tall side windows, lower north addition 3 windows, belfry gone by 1979 (not modelled), rock foundation.

Match evidence:
- Sierra Rd east of I-15; nearest candidate, rectangle 16.8x10.2 m area 171 m2, height 4.18 m
- Long axis E-W fits gable-front west + north side addition (left in front photo, right in rear photo)
- Mismatch: nomination original 50x42 ft (15.2x12.8 m) vs footprint 16.8x10.2 m merging main+1920s addition

Model: bespoke `pipeline/manual/80004273.py` (shared primitives `_lewis_clark_a_builder.py`, adapted from Oregon builder pattern; geometry decisions in the per-ref script; no generator, no Overpass).
File: `models/montana/lewis_and_clark/models-by-gers/fd0040cc-89b5-49c7-bcf9-f1049c358cb9.gltf` (42634 bytes, 254 tris, sha256 3e3ef96c7bb4…).

Iterations (2): render1: roof too shallow, diamond window square render2: steeper gable (ridge 8.05 m), true diamond gable window, chimney raised
Renders: render1, render2.

Gaps:
- Main/addition split inside merged rectangle inferred
- Front orientation (west) inferred from footprint axis + photo addition side, not stated in text
- Colours: dark red-brown from 'Little Red School' + B&W photos
- Candidates are cached 2026-11-18 queue geometry; GERS identity/geometry NOT re-verified against latest Overture 2026-12-16.0 (STAC) in this run.

### Judge (separate, 2026-12-28) — DEMOTED TO HELD
Scores 2/2.5/2.5/3.5/1.5 -> 2.5/3/3/3.5/1.5. Form fixes applied (vestibule widened to photo proportion, diamond enlarged, 3 south windows per front photo; render3), but footprint fit fails: merged rectangle 16.8x10.2 m / 171 m2 cannot contain the original 50x42 ft (15.2x12.8 m / 195 m2) block alone, let alone the 1920s addition; modelled main width 7.4 m vs 12.8 m nominal. Model moved to `conflation/lewis-clark-test/held/80004273.gltf` (held=true, overtureBuildingId=null), publishable GERS file removed, script updated to write held. Needs latest-Overture/satellite footprint split. Final: **held**.
