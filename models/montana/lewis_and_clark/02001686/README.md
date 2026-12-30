---
nrhp_ref: 02001686
name: null
state: montana
county: Lewis and Clark
city: null
address: null
gers_id: null
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/02001686/JUDGE.md
lon: null
lat: null
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001686
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/02001686/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
---

# 02001686 Regan, Thomas P., Cabin — tranche E rebuild (HELD)
Status: HELD — no cached Overture footprint within 350m, queue candidate 2.66km away; remote forest cabin absent from extract. Evidence-form candidate held=true, overtureBuildingId=null, not sited. Index/models-by-gers untouched.
Evidence: old docstring (L-plan peeled logs saddle-notched battered corners, rubblestone foundation/retaining/entry steps, massive battered rubblestone chimney, moderate roof exposed rafter tails wood shingles projecting gables, south 2/north 1/east 1 paired 4/4 windows + shutters, east main door, SW deck porch, rear kitchen).
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001686.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001686.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/02001686
Anchor: local (0,0)=estimated main-cabin centre, east=+x; NO GERS anchor. NRHP point -112.304138,46.578166 locator only.
Stages/improvements: 1 log massing, kitchen L, stone deck, battered chimney -> 2 door/windows/steps -> 3 log courses, shutters, rafter tails, decking.
Gaps: plan/heights estimated; siting footprint absent — field/latest-Overture rematch required.

## Round 6 (fix loop, stage 6 — sculptor, not judge)
FOOTPRINT IMPOSSIBLE in current Overture (held, evidence-form): latest 2026-12-16.0 rechecked 2026-12-29 via STAC/range-read (no Overpass). Location verified, not wrong-identity: nomination UTM 12/400137E/5158903 is NAD27, converts to -112.304174,46.578118 (~5m from NRHP point), 300yd N of Hwy12 crest/Walker Gulch per Section 7. Nearest footprint 5a26bf41 (OSM w853973502, 12m2) is 446m S; none within 350m; next cluster 512m+ E. Cabin extant per Historic Montana — absence is forest/ML-OSM omission, not demolished evidence. Needs OSM building addition / field footprint before GERS assignment; held=true, overtureBuildingId=null retained. Stage6: north shutters, board heads/sills proud S+N+E, saddle-notch corner log ends, wall baseColorFactor; contributing pit toilet 26m NE documented but not modelled (true offset would wreck bounds/render). `candidate.gltf`=stage6; iteration 6 two-panel standard+opposite. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Judge reviews

# JUDGE 02001686 Regan, Thomas P., Cabin — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3, footprintFit 1, mean 2.9
- Largest discrepancy: L-plan log cabin form credible (battered stone chimney, deck, shutters, rafter tails) but no cached Overture footprint within 350 m (queue candidate 2.66 km away); east entry plain.
- Judge fix: Stage 4 form-only: east shutters, stone chimney cap, east eave trim. Rendered iteration 4 (judge). Siting unchanged.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3, footprintFit 1, mean 3.0
- Verdict: HELD
- Reason: FootprintFit=1.0 <3. Held evidence-form, not sited; needs field/latest-Overture rematch.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 cae07379f223d58b45682c021f0b336a80c1540607428af97be5071b8ad41efb.
Footprint-impossible VERIFIED: latest Overture 2026-12-16.0 has no building within 350 m of the NAD27-verified point (-112.304174,46.578118); nearest is 5a26bf41 (OSM w853973502, 12 m2) 441 m south by judge measurement (sculptor: 446 m), next cluster 513 m+ east. held=true / overtureBuildingId=null in candidate extras is correct.
Scores F/M/O/D: 1.0 / 3.5 / 3.5 / 3.5 = 2.875
Why not pass: evidence-form cabin itself is credible (L-plan peeled-log massing, battered stone chimney, SW deck, paired windows + shutters, saddle-notch log ends, rafter tails; chimney overbright/oversized and rear kitchen block blank are residuals), but footprint 1.0 fails the bar outright — there is no GERS footprint to site it on. This is not a sculpt defect and must not be forced onto the 441 m-away footprint.
Largest fix: none in sculpt; needs OSM building addition / field footprint, then re-anchor + re-judge footprint.
**FAIL / HOLD CONFIRMED (evidence-form only, not publishable)**

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001686 — Thomas P. Regan Cabin, Helena (McDonald Pass)**

Verdict: HELD / unmatched — held model only
Source: NPS nomination Text+Photos PDFs fetched cache-miss sequential 2026-12-28, Section 7 read, photos #1-6 viewed (east, north, west, south, northeast, detail)
Evidence: 1-story L-plan peeled-log cabin oriented W-E, rubblestone foundation/retaining/stone steps, massive battered rubblestone chimney, moderate gable wood-shingle roof projecting at gable ends, south 2 paired 4/4 windows, north 1, east door + window, shutters, SW deck porch, rear kitchen projection
Footprint identity: no cached Overture footprint within 350 m; queue candidate 57a78c2f-f2c4-42e0-90c3-209da71ff22b is 2,661 m away. Remote forest cabin absent from ML/OSM extract. Not forced.
Model: held, plan 9.5x6 m + rear kitchen, eave 2.9 ridge 4.9 chimney 5.7, all estimated from nomination/photos. Bespoke pipeline/manual/02001686.py.
Iterations: 2. Render1 (SE, cf photo #5 NE/south): chimney underscaled, roof overhang excessive. Render2: chimney widened, overhang reduced. Judge: massing/openings/porch pass for held model; footprint fit FAIL by design.
Gaps: no footprint; dims estimated; needs OSM building addition / latest-Overture check at Walker Gulch site before GERS assignment.
Files: pipeline/manual/02001686.py; conflation/lewis-clark-test/held/02001686.gltf; render1; render2; this file.

### Judge (separate, 2026-12-28)
**Held confirmed.** No cached footprint within 350 m; queue candidate 2.66 km away. Note extras overtureBuildingId=''.
