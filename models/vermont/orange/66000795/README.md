---
nrhp_ref: '66000795'
name: Morrill, Justin Smith, Homestead
state: vermont
county: Orange
city: Strafford
address: S of the Common
gers_id: 13e35269-d4d6-47df-8fb8-5262a2a2608a
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Gothic identity
  is stronger: bargeboard pendants, finials, projecting three-arch bay, crenellated porch/library parapets,
  hood moldings and lightened flush-boarding match the front photo. Remaining: the two front dormers are
  sunk/illegible slits in the roof slope with no pointed hoods reading, gable upper windows/balconies
  in the photo are missing (blank gable triangles, blank rear gable), all windows are solid brown accent,
  and house/ell/library partition in the merged outline remains inferred.'
lon: -72.375146175
lat: 43.863397875000004
eave_height_m: 4.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000795.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000795.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000795
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Gothic identity
    is stronger: bargeboard pendants, finials, projecting three-arch bay, crenellated porch/library parapets,
    hood moldings and lightened flush-boarding match the front photo. Remaining: the two front dormers
    are sunk/illegible slits in the roof slope with no pointed hoods reading, gable upper windows/balconies
    in the photo are missing (blank gable triangles, blank rear gable), all windows are solid brown accent,
    and house/ell/library partition in the merged outline remains inferred.'
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: irregular merged house+ell+library outline; internal partition inferred from photos;
  anchor from named footprint
sculpt: sculpt.py
anchor:
  lon: -72.375146175
  lat: 43.863397875000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f2704c60041852c0db62c8fb82ee4540b16d5166031852c0f4684f6e80ee45405f1ca6c7001852c0b75ed38382ee454011db824a011852c0ecb314da83ee45404d3e8743001852c045cbcbab84ee454065d9dd4d011852c03e30366387ee4540930cef28041852c05792e11d85ee45400ab6b695031852c010d2ae9d83ee4540f2704c60041852c0db62c8fb82ee4540
  bbox:
  - -72.3752671
  - 43.8632944
  - -72.3750161
  - 43.8635067
publishable: false
---

# 66000795 — Morrill, Justin Smith, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` and compared with the nomination evidence and
the stage-3 render (regression pass). **Stage-3 verdict HELD (mean
3.00/5); stage-5 fix pending independent re-judge; no new score
claimed. Status held.**

## Evidence

1848-51 Justin Smith Morrill Gothic Revival 1.5-story house, horizontal flush-boarding, steep slate gable roof, irregular plan projecting front bay + rear ell, lathe/bandsaw cut-out gable decoration, carved finials on gable peaks and two front dormers, later SE library + dining extension + front porch with crenelated parapets, low brick foundation (Sec.7). Photos viewed: front/south elevation with bay windows, porch arch, dormers, two chimneys; rear/northwest with ell. Carriage shed east and horse barn north are separate candidates, not modelled.

## Match decision

REASSIGNED to named 'Justin Smith Morrill Homestead' 13e35269 score 55.3 dist 33.0m area 266m2; top candidate 66c90e7b (56.7, 13.3m, 106m2, unnamed) explicitly rejected - too small for house+ell, consistent with outbuilding; 3328dc70/338740ba/a0003459 rejected as barn/sheds/library site. Anchor = footprint ring vertex-mean (-72.375146175, 43.863397875000004), never
the NRHP point (-72.37474668412581, 43.86368063431818).
Footprint problem: irregular merged house+ell+library outline; internal partition inferred from photos; anchor from named footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.8m,
   total 10.6m. Main eave 4.8m, steep slate ridge 9.8m, finials/chimneys to 10.6m; Overture height 9.7m near ridge.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-3 candidate bytes 143194, sha256 8d9d306e416378d44b05e949f3851eb807e9d3906f6b8b9bc590230c3792a91f.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof
3.0, openings_bays 3.0, features 3.0,
materials_color 3.0, footprint_fit 3.0).
Largest discrepancy: Gothic Revival identity is under-modelled: lathe/bandsaw cut-out gable decoration, carved finials, crenelated porch/library parapets and projecting front bay windows are bands/blocks or missing, dormers are plain, and tan walls read darker than the light flush-boarding in photos. Irregular house+ell massing and steep slate roof are present but internal partition is inferred.
Identity: confident-reassigned (named 'Justin Smith Morrill Homestead', score 55.3, 33.0m; nearer unnamed top candidate rejected as too small/outbuilding). Footprint problem: irregular merged house+ell+library outline; internal partition inferred from photos; anchor from named footprint.

Stage-5 changes, addressing that discrepancy first: Gothic Revival identity strengthened: lathe/bandsaw cut-out bargeboard trim with hanging pendants stepped along both main gable slopes, carved finials (stem/ball/spike) on gable peaks and finials plus pointed hoods on the two front dormers, projecting front bay rebuilt with three arched bay windows plus side windows and a flat roof under the crenellated parapet, library roof/side window added under its crenellation, hood moldings over front and side Gothic windows, and wall colour lightened to the light flush-boarding in the photos.

Regression/detail pass vs stage 3: massing, footprint placement and all
openings not named above retained and regular; no unevidenced complexity
added (every new feature is in Section 7/photos, or, where the nomination
is not digitized, in the labelled substitute source); render compared with
the stage-3 render and nomination photos. `candidate.gltf` verified
identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py`
run (372484 bytes, sha256 ce8704284e80a084af9a972c7b048603448d18954a9dcb361c8693ecb97308cc).
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
