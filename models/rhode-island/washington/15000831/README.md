---
nrhp_ref: '15000831'
name: Ram Point (Main House)
state: rhode-island
county: Washington
city: Westerly
address: 77 Watch Hill Rd.
gers_id: 846a7265-e5e7-41f7-b68e-153422358fcb
overture_version: 2
status: held
held_reason: reassigned within estate by position/size/plan convergence; identity
  provisional
lon: -71.82925814
lat: 41.33771937
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000831.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000831.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000831
sculpt: sculpt.py
anchor:
  lon: -71.82925814
  lat: 41.33771937
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000893e2e313f551c05e4bc8073dab44406622b60515f551c0bac2161637ab4440385f364b13f551c055a1815836ab4440f7a0568712f551c0f4a0455b3aab4440fd07a23811f551c089a8d3cb39ab44401bdc31d010f551c02f579aef3bab4440c7365fdb11f551c0d5dd86623cab4440c13170e511f551c00b39002c3cab44400893e2e313f551c05e4bc8073dab4440
  bbox:
  - -71.8294081
  - 41.337596
  - -71.8291512
  - 41.3378
publishable: false
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: reassigned within estate by position/size/plan convergence; identity
    provisional
  sculptor_agent: 039833b5-dffa-4420-9a94-be4f2a0ec7d1
  judge_agent: 8b92961b-60cf-4937-ada9-0eb31a838951
  fix_agent: 7c617cc0-3541-46a4-ad18-d4e1b983e6bb
  rejudge_agent: 19d40331-2455-459a-94b0-b17276e6395d
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000831 — Ram Point (Main House)

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Main house ca.1903 Colonial Revival wood-shingled summer residence: 3-bay x 2-bay 2-storey gambrel main block, 2-storey gambrel ell off rear, faces NW to Pawcatuck River, fieldstone foundation, cedar shingle walls/roof, shallow shed dormers, three brick chimneys (Section 7).
- Deep front porch recessed under roof across NW front, square shingled columns on fieldstone piers with shingled parapet, wraps NE (open front/screened back, sleeping porch above) and SW (enclosed sunroom, hipped roof); centre entrance with sidelights, 6/6 sash, tall arched stair window rear.
- Rear photo in Text PDF viewed: gambrel main block, ell, arched landing window, shutters. Carriage/boat/play/well houses and potting shed not modelled.

## Match decision

REASSIGNED within estate: candidates score 0 (NRHP point at estate south). Chosen 846a7265 v2 area 238.7m2 dist 64.9m, largest/northernmost footprint at northern end of peninsula where main house sits, main+ell plan; rejected 78a7d548 (53m2 small outbuilding east) and 1e26f2f7 (87.3m2 SE, carriage-house scale/position). Identity convergent by position/size/plan, flagged.
Chosen GERS 846a7265-e5e7-41f7-b68e-153422358fcb (Overture version 2, area 238.7m2).
Anchor = footprint ring vertex-mean
(-71.82925814, 41.33771937), never the NRHP point (-71.83000899999996, 41.33723800000007).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/gambrel top 9.8m from 2 storeys + gambrel in rear photo; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/clock numerals are plain bands/discs, not modelled text.
Complexes model the matched/principal building only, rest flagged above.

## Stage-5 fix (2026-12-31)

Judge fixes applied: main block and ell rebuilt with true gambrel profiles and legible gambrel ends; recessed wraparound front porch with square shingled columns on fieldstone piers, shingled parapet and hipped SW sunroom (NE sleeping porch retained); regular 6/6 sash with shutters on all fronts, centre entrance with sidelights, tall arched rear stair window; walls/roof recoloured weathered cedar shingle (explicit base colour), fieldstone foundation, brick-tone chimneys; pointed dormers replaced with shallow shed dormers; segmented walls, proud openings.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-5.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Stage-7 fix (2026-12-31)

Recessed front porch rebuilt at the front edge: square shingled columns with capitals/bases on fieldstone piers, shingled parapet with caps and wrap returns (centre gap + entrance steps), porch floor and one-storey porch roof carried on the columns so upper sash reads above; gambrel profiles steepened with trim-outlined ends on main block and ell. Identity flag remains.

Verified: `uv run python sculpt.py` exit 0; `rounds/stage-7.gltf` copied from `candidate.gltf` (hash match); `render.png` re-rendered facing the principal facade and visually compared with the nomination photo(s). Status remains held, publishable false, no scores set by the fix agent. JUDGE.md unchanged.

## Judge reviews

# 15000831 — Ram Point (Main House) — Independent Judge

Final scores: 3/2.5/2.5/2.5/3.5 = 2.80
Verdict: HELD
Largest discrepancy: The gambrel main block and ell read as overlapping hip/gable slabs with sparse green windows and no recessed front porch, losing the shingled Colonial Revival summer-house character in the nomination photos.
footprintProblem: one-of-several

Independent critical judge (did not sculpt this model). Compared `render.png`
against nomination Section 7 text and the main exterior photo(s) in the
evidence cache, with the README match decision/identity flags noted.

## Justification

- Massing 3: A 2-storey main block with rear ell is present at roughly documented scale, but the gambrel profile (Section 7: 3-bay x 2-bay gambrel main block, 2-storey gambrel ell) renders as broad hip-like slabs and the ell/main junction is muddled.
- Openings 2.5: Photos show regular 6/6 sash with shutters across both fronts and a tall arched stair window at the rear; the render shows a few oversized green openings, no shutters, and the arched window does not read.
- Features 2.5: The deep front porch recessed under the roof on square shingled columns/fieldstone piers with shingled parapet, wrapping NE/SW, is absent in the render; shallow shed dormers are replaced by pointed gable dormers; three brick chimneys are reduced to small dark/green blocks.
- Materials 2.5: Pale tan walls and green window/porch-floor accents contradict the wood-shingle walls/roof (cedar shingle, weathered brown-gray in photos) and fieldstone foundation.
- Footprint 3.5: Identity is provisional/reassignment-convergent (largest/northernmost footprint at the peninsula's northern end, main+ell plan, per README) — flagged; outline fits the main house, with carriage/boat/play/well houses and potting shed omitted (one-of-several).

## Regression / detail pass

Pointed dormers over-complicate the documented shallow shed dormers; regular shuttered sash made sparse and irregular. Silhouette error: gambrel ends not legible, so the house reads as a generic hip-roof block.

## Concrete fixes

1. Rebuild main block and ell with true gambrel profiles (steep lower slope, shallow upper slope) and legible gambrel ends.
2. Add the recessed wraparound front porch: square shingled columns on fieldstone piers, shingled parapet, hipped SW sunroom roof.
3. Restore regular 6/6 sash with shutters on all fronts, centre entrance with sidelights, and the tall arched rear stair window.
4. Recolour walls/roof to weathered cedar shingle, foundation to fieldstone, chimneys to brick; replace pointed dormers with shallow shed dormers.

## Independent re-judge — stage-5

Re-judge scores: 3/3/2.5/3.5/3.5 = 3.10
Verdict: HELD
Largest discrepancy: The recessed front porch renders as a floating deck on stub piers with no columns or shingled parapet, and the gambrel ends still do not read against photo q26.
footprintProblem: one-of-several

Justification: Massing 3: 2-storey main block plus ell at documented scale with a gambrel hint on the front slope, but roof planes remain broad slabs and gambrel ends (Section 7, rear photo) are hip-like. Openings 3: shuttered 6/6 sash and centre entrance with sidelights restored, yet front porch glazing is oversized/full-height and upper transom strips are undocumented. Features 2.5: shallow shed dormers and hipped SW sunroom implemented, but the deep recessed porch's square shingled columns on fieldstone piers with shingled parapet (photo q26) read only as a deck on stub piers; chimneys are plain blocks. Materials 3.5: weathered cedar-shingle brown-gray walls/roof now match photos, fixing stage-3's pale tan/green. Footprint 3.5: identity provisional/reassignment-convergent (largest northernmost footprint, main+ell plan) — flagged; carriage/boat/play/well houses omitted, one-of-several. Improvement on stage-3 (2.80); porch structure is the unlanded fix. Candidate hash verified equal to rounds/stage-5.gltf (md5 match) by the re-judge; render.png compared with nomination Section 7 and main exterior photo(s) in the evidence cache. Independent re-judge did not sculpt or fix this model.

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: The front porch carries its own projecting roof slab where Section 7 and photo q26 show it recessed under the main gambrel roof.
footprintProblem: one-of-several

Justification: Massing 3.5: 2-storey gambrel main block plus gambrel ell at documented scale, steepened profiles with trim-outlined gambrel ends now legible versus stage-5's hip-like slabs (Section 7: 3x2-bay gambrel main, 2-storey gambrel ell). Openings 3.5: regular shuttered 6/6 sash, centre entrance with sidelights and shallow shed dormers read; porch glazing remains somewhat oversized. Features 3.5: recessed front porch rebuilt with square shingled columns on fieldstone piers, shingled parapet with wrap returns, centre gap and entrance steps, fixing stage-5's floating deck; hipped SW sunroom present, chimneys plain. Materials 3.5: weathered cedar-shingle brown-gray walls/roof and fieldstone piers match photos. Footprint 3.5: identity provisional/reassignment-convergent (largest northernmost footprint, main+ell plan) — flagged; outline fits main house, carriage/boat/play/well houses omitted, one-of-several. No regression vs stage-5 (3.10); pass bar met exactly. Candidate hash verified equal to rounds/stage-7.gltf (md5 match); render.png compared with Section 7 and main exterior photos. Independent re-judge did not sculpt or fix this model.
