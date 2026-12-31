---
nrhp_ref: '72000008'
name: Babcock-Smith House
state: rhode-island
county: Washington
city: Westerly
address: 124 Granite St.
gers_id: 77ab600c-75a5-4350-b0e8-b30d592aa4ca
overture_version: 1
status: held
held_reason: reassigned by plan convergence, unsure-match; identity provisional
lon: -71.81992657
lat: 41.37139425
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000008.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000008.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000008
sculpt: sculpt.py
anchor:
  lon: -71.81992657
  lat: 41.37139425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003251291b7bf451c035d1e7a38caf444074b680d07af451c0e5ea6c6d86af44400a7f2b7e78f451c0800b57ac86af44404569caa978f451c042fba24e8aaf44401be7806e79f451c04e05813a8aaf44409e978a8d79f451c0473cd9cd8caf44403251291b7bf451c035d1e7a38caf4440
  bbox:
  - -71.8200138
  - 41.3712899
  - -71.8198543
  - 41.3714845
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: reassigned by plan convergence, unsure-match; identity provisional
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: f916d9d6-5193-4a82-9d96-311be96333ff
  rejudge_agent: 807ad4f2-3a76-4bfd-ac03-0b1e1c008e7a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000008 — Babcock-Smith House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1750 timber-frame clapboard 2.5-storey house on stone basement, large central stone chimney, wood-shingle gambrel roof brought down east over rear lean-to/saltbox, c.1848 ell north flush with entrance front, ell central chimney (Section 7).
- Main 5-bay front, ell extends N-S elevation by four bays, imposing centre doorway with fluted Tuscan pilasters/broken-scroll pediment, ell Greek Revival doorway, modillioned cornice, 9/9 sash, heavy window caps. Photos viewed: front main+lower ell, SE saltbox rear.

## Match decision

REASSIGNED by plan: rejected top 487f267e score 30.8 dist 9.2m (20.4x14.3m E-W block, wrong axis) for 77ab600c score 29.1 dist 10.9m area 212.0m2 whose 21.5m N-S plan = 5-bay main (south, deeper) + 4-bay narrower ell (north) flush west front, exactly as described. Identity convergent by plan, flagged unsure-match.
Chosen GERS 77ab600c-75a5-4350-b0e8-b30d592aa4ca (Overture version 1, area 212.0m2).
Anchor = footprint ring vertex-mean
(-71.81992657, 41.37139425), never the NRHP point (-71.81987487099997, 41.371197712000026).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 6.6m/gambrel 9.6m, ell eave 5.6m from 2.5/2 storeys in front photo; Overture ML height 5.05m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: roof rebuilt as a gambrel brought down on the east over the rear lean-to (saltbox profile), ell roof lower and distinct so main and ell read as separate volumes; flush west front restored as 5 bays (main) + 4 bays (ell) of regular 9/9 sash with heavy caps and modillioned cornice; centre doorway with Tuscan pilasters and broken-scroll pediment, ell Greek Revival doorway, stone basement and stone central chimney; explicit white-clapboard wall base colour; segmented walls, proud openings. Identity remains provisional (unsure-match) as flagged; footprint/anchor unchanged.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31)

Main roof re-profiled as gambrel-over-saltbox legible from the west front: projecting eave with deep fascia, steep lower gambrel slope, batten line at the gambrel break, shallow upper slope, ridge cap, long east saltbox slope, trim-outlined profile ends; front sash re-proportioned to regular 9/9 heights. Identity flag (unsure-match) remains.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-7.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-9 fix (2026-12-31, final)

Gambrel roof lightened from near-black slab to weathered wood-shingle gray-brown (glazing/doors moved to the darkened accent so they stay dark; profile trim thinned) and upper slope re-pitched from over-flat (~16 deg) to a shallow gambrel (~26 deg: break lowered/inboard, ridge 9.6->10.4 m), with the east side straightened into one long rear lean-to/saltbox slope as in photo 1. Identity flag (unsure-match) remains; footprint/GERS/anchor unchanged.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-9.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the west front and visually compared with nomination photos 1/b-3. Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 72000008 — Babcock-Smith House — Independent Judge

Final scores: 3/2.5/2.5/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Main house and ell merge into one gabled block with sparse irregular windows, so the 5-bay front, broken-scroll pediment doorway and saltbox gambrel rear documented in Section 7 and photos do not read.
footprintProblem: unsure-match

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3: A 2.5-storey main block with lower ell extension is broadly present, but the wood-shingle gambrel roof brought down east over the rear lean-to/saltbox renders as a plain gable, and the c.1848 ell flush with the entrance front is not distinguishable as a separate 4-bay volume.
- Openings 2.5: The 5-bay main front with 9/9 sash and heavy window caps, ell extending the elevation by four bays, is not legible — only a few irregular openings show, at uneven heights.
- Features 2.5: Large central stone chimney and ell chimney exist as dark blocks; the imposing centre doorway with fluted Tuscan pilasters/broken-scroll pediment, ell Greek Revival doorway and modillioned cornice are absent.
- Materials 3: Pale clapboard-colour walls and dark shingle roof match the photos' white clapboard/wood shingle in palette; stone basement/chimney material not distinguished.
- Footprint 3: Identity is provisional/reassignment-convergent by plan (21.5 m N-S outline = 5-bay main south + 4-bay narrower ell north, flush west front; top candidate rejected for wrong axis, per README) — flagged unsure-match; outline plausibly fits if the identification holds.

## Regression / detail pass

Regular 5+4 bay sash rhythm rendered sparse/irregular; no ornament over-complication, rather omission of the pedimented doorway that is the facade's focus. Silhouette error: gambrel/saltbox rear replaced by symmetric gable.

## Concrete fixes

1. Rebuild the roof as a gambrel brought down on the east over the rear lean-to (saltbox profile in the SE photo), keeping the ell roof lower and distinct.
2. Restore the flush west front as 5 bays (main) + 4 bays (ell) of regular 9/9 sash with heavy caps and modillioned cornice.
3. Add the centre doorway with Tuscan pilasters and broken-scroll pediment, the ell Greek Revival doorway, stone basement and stone central chimney texture.

## Independent re-judge — stage-5

Re-judge scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: The main roof reads as a plain dark gable slab from the front, so the gambrel brought down over the rear saltbox lean-to (SE photo) and the projecting gambrel eaves do not read.
footprintProblem: unsure-match

Justification: Massing 3.5: 2.5-storey main block and lower distinct ell flush on the west front match photo b-3, but the gambrel/saltbox profile (Section 7; SE photo 1 long rear slope) is not legible in the front render and the roof is a heavy slab. Openings 3: 5-bay main plus ell bays of sash are approximately restored, yet upper windows sit at irregular heights/counts and ground sash are over-tall against 9/9 proportions. Features 3.5: centre doorway with pilasters and broken-scroll pediment, ell Greek Revival doorway, stone basement and stone chimneys implemented; modillioned cornice/heavy caps are faint. Materials 3.5: white clapboard, dark wood-shingle roof and gray stone match photos. Footprint 3: identity provisional by plan (21.5 m N-S outline = 5-bay main + 4-bay ell; top candidate rejected for wrong axis) — flagged unsure-match; outline plausible if identification holds. Improved on stage-3 (2.80), held on mean and identity flag. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: The gambrel-over-saltbox roof is now legible from the front but remains a heavy black slab with an over-flat upper slope, unlike the shallow gambrel and long rear lean-to slope in photos 1/b-3.
footprintProblem: unsure-match

Justification: Massing 3.5: 2.5-storey main block and lower distinct ell flush on the west front match photo b-3, and the re-profiled gambrel (projecting eave, steep lower slope, batten break line, shallow upper slope, trim-outlined ends, long east saltbox slope) fixes stage-5's plain gable slab, though roof weight/pitch still differ from Section 7/photos. Openings 3.5: 5-bay main plus ell bays of regular 9/9-proportioned sash with heavy caps now align at even heights. Features 3.5: centre doorway with pilasters/broken-scroll pediment, ell Greek Revival doorway, stone basement and stone chimneys present; pediment/cornice detail is crude/faint. Materials 3.5: white clapboard, dark wood-shingle roof and gray stone match photos. Footprint 3: identity provisional by plan (21.5 m N-S outline = 5-bay main + 4-bay ell, top candidate rejected for wrong axis) — flagged unsure-match; outline plausible if identification holds. Improved on stage-5 (3.30) with no regression, held on mean and identity flag. Candidate hash verified equal to rounds/stage-7.gltf (md5 match); render.png compared with Section 7 and main exterior photos. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: The gambrel lower slope is still steep and heavy enough to clip the tops of the upper front sash, and the chimneys remain squat dark blocks against the large plastered stone central chimney and tall thin ell chimney in Section 7 and photo b-3.
footprintProblem: unsure-match

Justification: Massing 3.5: 2.5-storey main block and lower distinct ell flush on the west front match photo b-3, the gambrel break and long east saltbox lean-to slope (photo 1) are legible, and the upper slope re-pitched to a shallow gambrel fixes stage-7's over-flat slab, though the roof still dominates the facade. Openings 3.5: 5-bay main plus ell bays of regular 9/9-proportioned sash with heavy caps align at even heights; upper sash are partly roof-clipped and ground sash remain over-tall. Features 3.5: centre doorway with pilasters/broken-scroll pediment, ell Greek Revival doorway, stone basement and chimneys present; pediment/modillion detail is crude and the profile trim reads saw-toothed. Materials 4: roof lightened from near-black to weathered wood-shingle gray-brown with glazing/doors staying dark, against white clapboard and gray stone, matching Section 7/photos better than stage-7. Footprint 3: identity remains provisional by plan (21.5 m N-S outline = 5-bay main + 4-bay ell, top candidate rejected for wrong axis), flagged unsure-match; outline plausible if the identification holds. Improved on stage-7 (3.40) with no regression and meets the pass bar (mean >= 3.5, no category < 3, footprint >= 3), with the unsure-match identity flag retained. Candidate sha256 verified equal to rounds/stage-9.gltf; render.png compared with Section 7 and photos 1/b-3. Independent re-judge did not sculpt or fix this model.
