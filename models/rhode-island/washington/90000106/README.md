---
nrhp_ref: '90000106'
name: Perry--Carpenter Grist Mill
state: rhode-island
county: Washington
city: South Kingstown
address: 364 Moonstone Beach Rd.
gers_id: a4695228-9dc4-4c78-9e95-df5c0849c821
overture_version: 1
status: held
lon: -71.57488135
lat: 41.39206172
eave_height_m: 5.2
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000106
sculpt: sculpt.py
anchor:
  lon: -71.57488135
  lat: 41.39206172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0884913cae451c02fde8fdb2fb2444050c82995cbe451c0f34f15f82fb24440682101a3cbe451c071a5434c2eb24440f8e12021cae451c042f394302eb24440e0884913cae451c02fde8fdb2fb24440
publishable: false
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-small
---

# 90000106 — Perry--Carpenter Grist Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- Plain 1-story rectangular roughly 38x20ft post-and-beam mill oriented east-west; western section flank-gable roof, eastern turbine extension shed roof; wood shingles walls and roof, stone/concrete foundation.
- Single entrance north elevation, single 6/6 double-hung window in each elevation except blank west; plain flat-board surrounds. Steep slope leaves full-height basement exposed/open on south, carried on large square timber posts. Photos ph-01 north, ph-03 south/west viewed (red front in later sources not in nomination photos; weathered shingle modelled).

## Match decision

NRHP point (-71.57263,41.38580) is ~800m SE of the mill; stored candidates there are neighbours, rejected. Nomination UTM 19/284690/4585260 (NAD27) converts to (-71.57474,41.39196); chosen a4695228 from overture-ri-candidates.json at that location, bbox 7.7x5.6m area43.4m2 vs documented 11.6x6.1m/71m2: partial footprint (gable section), shed extension modelled beyond it. Identity assumptive/partial, held. Mapillary panoramas: none within 300m of corrected location.
Chosen GERS a4695228-9dc4-4c78-9e95-df5c0849c821 (Overture version 1, footprint area
43.4m2, Overture height 3.7508738040924072). Anchor = footprint ring
vertex-mean (-71.57488135, 41.39206172), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 5.6m /
   total 7.4m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

open south basement on square posts (black solid removed; stone foundation walls only at north/east grade), turbine pit as void in stone curb, eave lowered to 1 story over basement, crisp north door+stoop and single 6/6 per non-west elevation (west blank kept), weathered shingle base colour. Partial footprint unchanged/flagged.
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

north entrance now at grade: stepped grade bank up to the door sill (1 story at north grade, ph-01), plain dark door with stone stoop and no transom hole, tall pale foundation toned to dark stone; south basement open legibly on five large square posts under a sill beam with recessed dark back wall and open void between (ph-03, render faces south); extension walls stepped to the shed-roof underside closing the wall/roof gap. Partial footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

turbine-extension roof rebuilt as one clean segmented shed plane from the gable wall (flashing strip at junction); main gable roof east end flush with gable triangle above the shed roof (ph-01), no overhang flap tangling into extension planes; extension N/S wall tops slope with the roof (no stepped sawtooth); crude dark staircase replaced by flat north grade terrace at door-sill level with short outer slope (ph-01 flat north lawn; north door at grade and open south basement on posts confirmed at stage-7 kept); wood-shingle butt-course lines on walls and course texture (TEXTURE shingle->clapboard: plain_texture has no shingle kind, wall texture was flat); granite-slab pier beside SE turbine pit (Section 7); sign panel moved west of north window (ph-01). Partial footprint remains, so held.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 90000106 Perry--Carpenter Grist Mill (independent critical judge, tranche W7)

Final scores: 3/3/3/2.5/2 = 2.7
Verdict: HELD
Largest discrepancy: The footprint is only the partial gable section (43.4 m2 vs documented ~71 m2), so the shed-roof turbine extension is modelled beyond the anchored footprint and the black basement mass is oversized.
footprintProblem: too-small

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 3 — Western flank-gable section + lower eastern shed-roof extension and south posts are recognisable vs Section 7's plain 1-story ~38x20 ft rectangle (photos ph-01 north, ph-03 south/west); the block reads too tall/long and the exposed basement is a heavy black solid rather than open post-supported space.
- **Openings:** 3 — Documented fenestration is genuinely sparse (single north entrance, one 6/6 window per elevation except blank west), and the render's one window per visible elevation is broadly right; windows are small/distorted and the north door is not legible.
- **Features:** 3 — Large square timber posts carrying the south side and the turbine-extension step are present; foundation/turbine pit detail is a black blob and no entrance stoop/door reads.
- **Materials:** 2.5 — Wood-shingle walls and roof (Section 7) render as smooth tan walls with a brown roof; no shingle texture/weathering, though the palette is closer than the stone houses.
- **Footprint:** 2 — README: rematch at nomination UTM (NRHP point ~800 m off), identity assumptive/partial; chosen footprint 43.4 m2, bbox 7.7x5.6 m vs documented 11.6x6.1 m/71 m2 — too small, extension outside it.

## Regression / detail pass
Sparse openings are correct here — do not add regular windows. Regression is the solid black basement/turbine mass and floating-post look, which overstates solidity where photos show open space under the south side.

## Concrete fixes
1. Open up the south basement: recess/remove the black solid, keep large square posts and a stone/concrete foundation edge, show the turbine pit as a void.
2. Correct proportions toward 38x20 ft and lower the eave so it reads 1 story over the exposed basement, not 2 stories.
3. Make the single north entrance and one 6/6 window per non-west elevation crisp rectangles with flat-board surrounds; keep west blank.
4. Add wood-shingle texture/colour variation to walls and roof; flag the partial-footprint anchor in the model package.

## Independent re-judge — stage-5
Re-judge scores: 3/3/2.5/2.5/2 = 2.6
Verdict: HELD
Largest discrepancy: The north entrance still sits atop a tall solid pale foundation wall with stairs, so the 1-story mill at north grade and open post-supported south basement do not read in the render.
footprintProblem: too-small
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3: western flank-gable section plus lower eastern shed-roof turbine extension are recognisable against Section 7/photos ph-01/ph-03, but the block still reads two levels over a tall foundation. Openings 3: single north door with stoop and one window are broadly correct and west blankness is kept, yet an extra transom/hole above the door and a gap in the extension wall are undocumented. Features 2.5: black basement solid is gone and a square post is visible at the side, but the open south basement/turbine-pit void is not demonstrated from the principal render and foundation walls dominate. Materials 2.5: weathered brown shingle tone is closer, with no shingle texture and an over-pale foundation. Footprint 2: partial 43.4 m2 footprint vs documented ~71 m2, extension beyond it, assumptive rematch. Regression vs stage-3: black mass removed, but new wall/roof gap at the extension and raised north entrance remain.

## Independent re-judge — stage-7
Re-judge scores: 3/3.5/3/2.5/2 = 2.8
Verdict: HELD
Largest discrepancy: The partial footprint (43.4 m2 vs documented ~71 m2) leaves the shed-roof turbine extension beyond the anchored outline, and its roof planes still tangle into overlapping flaps.
footprintProblem: too-small
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf; south render plus independent north/east/west renders checked. Massing 3: 1-story western flank-gable section and lower eastern shed extension read, north door now sits at the top of a stepped grade bank and the south basement is open on large square posts as in Section 7/photos ph-01/ph-03, but the grade bank is a crude dark staircase and the extension roof overlaps itself. Openings 3.5: single north door, one 6/6 window per non-west elevation and blank west are correct; glazing shards are gone. Features 3: open post-supported basement, sill beam and recessed back wall landed; turbine pit/void and foundation detail remain dark blocks. Materials 2.5: weathered shingle tone, no shingle texture, foundation/grade over-dark. Footprint 2: assumptive rematch at nomination UTM, partial outline, extension outside it. Regression vs stage-5: raised north entrance/transom hole and solid basement fixed; extension roof tangle persists.

## Independent re-judge — stage-9
Re-judge scores: 3/3.5/3/3/2 = 2.9
Verdict: HELD
Largest discrepancy: The partial footprint (43.4 m2 vs documented ~71 m2) leaves the shed-roof turbine extension beyond the anchored outline, and the flat north terrace is an oversize slab.
footprintProblem: too-small
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (d481e04b). Own renders az0 (south)/az180 (north)/az90/270 vs photos ph-01/ph-03/Section 7. Massing 3: 1-story western flank-gable section plus lower eastern shed extension; stage-7 roof-flap tangle fixed — extension roof is now one clean segmented shed plane flush at the gable — but the north grade terrace replacing the staircase is a huge flat brown plane dominating the north view, larger than the documented flat lawn at sill level. Openings 3.5: single north door at grade, sign panel west of north window, one 6/6 window per non-west elevation, blank west kept, no shards. Features 3: open south basement on large square posts preserved, sill beam/recessed back wall, granite pier by turbine pit; basement still reads dark/solid behind posts from south. Materials 3: weathered-brown shingle tone explicit with butt-course lines on walls; courses are dashed/regular and roof shingles remain smooth. Footprint 2: assumptive rematch at nomination UTM, partial outline, extension outside it — identity/footprint cap, not fixable by sculpting. Regression vs stage-7: roof tangle and staircase fixed, terrace slab is a new oversize-plane defect; sparse fenestration correctly not regularised.
