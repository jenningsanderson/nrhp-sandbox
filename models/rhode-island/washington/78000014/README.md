---
nrhp_ref: '78000014'
name: Baptist Church in Exeter
state: rhode-island
county: Washington
city: Exeter
address: N of Arcadia on RI 165
gers_id: 4e93ad94-a539-4174-9637-4b7eea450244
overture_version: 4
status: held
lon: -71.70960625000001
lat: 41.577022625
eave_height_m: 4.6
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000014
sculpt: sculpt.py
anchor:
  lon: -71.70960625000001
  lat: 41.577022625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c41d143969ed51c08bb26d07d9c94440c41d143969ed51c0ad20bc2cdcc944408f0a52df68ed51c0ad20bc2cdcc944408f0a52df68ed51c0c4e68821dec944408253c48e6bed51c0c4e68821dec944408253c48e6bed51c0ad20bc2cdcc94440b14d2a1a6bed51c0ad20bc2cdcc94440b14d2a1a6bed51c08bb26d07d9c94440c41d143969ed51c08bb26d07d9c94440
  bbox:
  - -71.7096898
  - 41.5769357
  - -71.7095259
  - 41.5770914
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: 3b84f660-09b7-4806-8692-ae5a97b47588
  rejudge_agent: 9ae090f3-5d1d-473a-b2cb-2e0f81d61dd7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000014 — Baptist Church in Exeter

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000014.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1838 Chestnut Hill Baptist Church: rectangular white wood-frame end-gable Greek Revival meetinghouse facing south, small square ridge-mounted belfry above single front entrance (photo 1).
- Pedimented facade fronted by screen of four projecting panel-fronted pilaster-like piers; double-door entrance surmounted by Greek-key fretwork panel; facade flush horizontal siding, sides/rear clapboard.
- Side walls: large square-head double-sash windows (three 12/12 each side) with black solid shutters bearing white crosses; plain windowless rear with raking cornices/cornice returns. Belfry anthemion cresting replaced after 1938. Mid-1950s one-storey clapboard Sunday school/parish house at back extending east, flank-gable with end-gable east wing.

## Match decision

Chosen candidate 0 (4e93ad94) score 90.0 point-in-footprint dist 0 area 189.3m2, sole candidate: south church block 9.5x10.6m + wider north parish block in one merged footprint; church modelled at full height, parish lower. Identity certain, footprint merged.
Chosen GERS 4e93ad94-a539-4174-9637-4b7eea450244 (Overture 2026-12-16.0 version 4, area 189.3m2).
Anchor = footprint ring vertex-mean (-71.70960625000001, 41.577022625), never the NRHP point [-71.70959695699997, 41.57694336000003].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.6m /
   total 10.2m from documented storeys/form and photos
   (Overture height: 3.632652997970581).
Gaps/inference: Greek-key fretwork and shutter crosses are plain bands/blocks; parish east wing not separated in merged footprint, modelled as one flank-gable block. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): belfry shrunk to 1.9 m square ridge-mounted box with louvred faces, shallow cap and anthemion crest teeth; three equal side windows with black shutters/white crosses; white flush front vs clapboard sides; Greek-key panel over double door; parish house separated from church roof with distinct lower east end-gable wing. Walls/roofs panelized so openings read in centroid-sorted renders; explicit wall/trim colours.

Stage-7 (re-judge fixes): side 12/12 units widened (1.35 m proud grey sash, white meeting rail/mullion) flanked by 0.58 m black solid shutters with thick proud white crosses per Section 7/photo 1; main ridge lowered 7.8->7.35 m and crest teeth shortened (roof steep/crest noise); Greek-key panel enlarged. No fix rejected; merged parish footprint remains, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours from stage-5 kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

Stage-9 (final fix iteration, stage-7 re-judge): side 12/12 sash rebuilt as pale glazing cells (3x4 per sash) proud of a white backing so the cell gaps read as the white muntin grid, white casing around the sash, a clear strip of wall, then black shutters as four stacked panels bearing a narrow white plus (upright + crossbar, arms stopping short of the edges) -- sash/shutter no longer merge into dark units and crosses no longer read as diagonal X marks. No fix rejected; merged parish footprint remains, so held. Footprint/GERS/anchor unchanged; panelized walls, opening offsets and explicit base colours kept. Verified: `uv run python sculpt.py` exit 0, `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match), `render.png` re-rendered facing the principal facade and viewed against the nomination photo(s). Status held, publishable false, no scores claimed; JUDGE.md unchanged.

## Judge reviews

# JUDGE — 78000014 Baptist Church in Exeter

Final scores: 2.5/2.5/2.5/3/3 = 2.7
Verdict: HELD
Largest discrepancy: The belfry is grossly oversized — a wide flat-capped block — where Section 7 and photo 1 show a small square ridge-mounted belfry.
footprintProblem: too-big

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-78000014.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 2.5: end-gable church plus lower parish block is recognisable, but the belfry dominates the silhouette and the church/parish roofs merge into one dark mass; documented form is a modest meetinghouse with a small belfry above the entrance.
- Openings 2.5: rendered side shows two irregular dark windows instead of three large square-head 12/12 windows per side; black shutters with white crosses are absent and belfry louvres read as single dark holes.
- Features 2.5: pediment and projecting pilaster-like piers are present, but Greek-key fretwork over the double door is missing and anthemion cresting is token blobs on an oversized cap.
- Materials 3: beige walls/dark roof versus white flush siding front and clapboard sides in photo 1; no front/side siding distinction.
- Footprint 3: identity certain (sole candidate, point-in-footprint) but the 189.3 m2 footprint merges church and 1950s parish house, so it is too big for the historic church alone; parish east wing is not separated.

## Regression / detail pass

Silhouette-detail error: a small belfry has been inflated into the building's largest feature. Regular three-window side rhythm made irregular (two uneven windows); shutter crosses simplified away while cresting blobs add noise.

## Concrete fixes

1. Shrink belfry to a small square ridge-mounted box with louvred faces, shallow cap and a simple anthemion crest line.
2. Restore three equal square-head 12/12 windows per side with black shutters bearing white crosses.
3. Whiten walls, distinguish flush front siding from clapboard sides, and add the Greek-key panel over a clear double door.
4. Separate parish-house roof/eave from the church roof and model its east end-gable wing as a distinct lower volume.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3/3.5/3.5/3 = 3.3
Verdict: HELD
Largest discrepancy: The three large square-head side windows still read as narrow vertical slits and the black shutters with white crosses are not legible.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: the belfry fix is implemented — a much smaller square ridge-mounted box with louvred faces, shallow cap and crest teeth above the front entrance, per Section 7/photo 1 — and the parish house/east wing now read as distinct lower volumes, a clear improvement on stage-3; the main roof remains too steep and tall against photo 1 and the crest teeth are noisy. Openings 3: three side windows are restored in count but render as narrow slits rather than large square-head 12/12 sash, and shutter crosses do not read; the double door is present. Features 3.5: pediment, pilaster-like piers and a Greek-key panel over the door are now present, though the panel is small. Materials 3.5: white walls with a darker roof match photo 1, with flush-front/clapboard-side distinction only weakly legible under panel triangulation. Footprint 3: identity certain (sole candidate, point-in-footprint) but the 189.3 m2 footprint merges church and 1950s parish house, hence too-big for the historic church alone. No regression beyond crest noise; held on mean and window legibility. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).

## Independent re-judge — stage-7
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The widened side windows and black shutters still merge into dark units whose white crosses read as diagonal X marks rather than large 12/12 sash flanked by cross-bearing shutters.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: end-gable white meetinghouse, small square ridge belfry and distinct lower parish/east-wing volumes match Section 7/photo 1, and the lowered ridge helps, though the main roof remains steep and dark. Openings 3.5: three side units are now wide and regularly spaced with black shutters and white crosses attempted, improving on stage-5 slits, but sash/shutter boundaries and cross shape do not read cleanly; double door is present. Features 3.5: pediment, pilaster-like piers, enlarged Greek-key panel, louvred belfry and shortened crest are legible in outline. Materials 3.5: white walls and dark roof match photo 1, flush-front versus clapboard-side distinction weak. Footprint 3: identity certain, but the merged church-plus-1950s-parish footprint remains too-big for the historic church alone. No material regression from stage-5; held on mean. Candidate.gltf hash-matches rounds/stage-7.gltf (verified sha256).

## Independent re-judge — stage-9
Re-judge scores: 3.5/3.5/3.5/3.5/3 = 3.4
Verdict: HELD
Largest discrepancy: The side sash/shutter units still do not read as large square-head 12/12 windows flanked by solid black shutters with white crosses, as in Section 7 and photo 1.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 3.5: end-gable white meetinghouse, small square ridge belfry and distinct lower parish/east-wing volumes match Section 7/photo 1, though the main roof remains steep and dark and the belfry cap is broad. Openings 3.5: three side units are regularly spaced and the pale glazing-cell grid and horizontal crossbars are now partly separated from the sash, improving on the stage-7 merged dark units, but the shutters do not render as solid black panels, the uprights of the white plus crosses are not legible, and the sash still reads narrow rather than large and square-headed; the double door is present. Features 3.5: pediment, pilaster-like piers, Greek-key panel, louvred belfry and crest are legible in outline. Materials 3.5: white walls and dark roof match photo 1, with flush-front versus clapboard-side distinction and black shutter colour weak in the render. Footprint 3: identity certain (sole candidate, point-in-footprint), but the merged church-plus-1950s-parish footprint remains too-big for the historic church alone. No material regression from stage-7 (same envelope); held on mean. Candidate.gltf hash-matches rounds/stage-9.gltf (verified sha256).
