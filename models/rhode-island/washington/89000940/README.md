---
nrhp_ref: '89000940'
name: Druidsdream
state: rhode-island
county: Washington
city: Narragansett
address: 144 Gibson Ave.
gers_id: 8ac729f0-7151-495e-9bf4-1295f13b73f6
overture_version: 3
status: held
lon: -71.46241174
lat: 41.4171729
eave_height_m: 7.2
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000940
sculpt: sculpt.py
anchor:
  lon: -71.46241174
  lat: 41.4171729
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000475c5bd397dd51c0083653c664b54440000cba7397dd51c013f241cf66b544409bbc129296dd51c0f5204e7166b54440ef47403b96dd51c0dd346c4a68b54440ee72b62597dd51c0b944e4aa68b54440a1a75c3c97dd51c0ad82bd2e68b544409ae1500999dd51c0a76329ed68b54440db711ea999dd51c055151a8865b54440b7f4c3639add51c0d2ee46d565b54440b1be26109bdd51c0d4426e2b62b54440beeb7df497dd51c05727c2e160b54440fac1af4797dd51c0ea92718c64b54440475c5bd397dd51c0083653c664b54440
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: e574a858-5cda-444c-962a-e0957080cb66
  judge_agent: 4bcad61a-8d04-457d-971c-bb39acd60337
  fix_agent: a7c96eb1-2558-4359-a943-8a0cdbe35fdd
  rejudge_agent: 9f09f331-2634-4496-96ec-9aabfb5bd689
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: too-big
---

# 89000940 — Druidsdream

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30.
Rendered `render.png` with `pipeline/render_gltf_png.py` and compared with
the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed. Held, ships with quality noted.**

## Evidence (nomination Section 7 read; photos viewed)

- 2.5-story random-coursed rough pinkish-buff granite house 1884, main block 50x38ft, rear (north) ell 38.5x28.5ft, shallow south gabled pavilion, cruciform plan, steep cross-gable asphalt roof.
- South 3-bay facade: central pavilion French doors, carved lintel (plain band modelled, no text), 2nd-story French doors with iron rail, attic window; flanking 6/6 sash + gable dormer each side; 2 dormers rear main, dormers both ell sides; 4/4 attic sash.
- Pairs of slender brick interior end chimneys at three gable ends; west 1-story porch (concave pyramidal copper roof, Adamesque piers), NE ell shed porch, masonry terrace/steps south. Photos ph-01 south, ph-03 doorway detail viewed.

## Match decision

Stored top candidate 80d6eae2 (13.1m2, 2.4m) is a shed fragment, rejected. Chosen 8ac729f0 named 'The Richards Bed and Breakfast' score33.1 dist6.9m area351.5m2: Druidsdream was rehabilitated/operated as a B&B, cruciform outline and 50x38ft main + ell dimensions converge; identity assumptive, footprint oversize vs documented ~278m2 (porch/terrace merged).
Chosen GERS 8ac729f0-7151-495e-9bf4-1295f13b73f6 (Overture version 3, footprint area
356.3m2, Overture height 7.858884811401367). Anchor = footprint ring
vertex-mean (-71.46241174, 41.4171729), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 7.2m /
   total 10.9m from documented stories/form and photos.
Gaps/inference: unseen elevations follow the documented rhythm; fine
ornament is bands/blocks; lettering is plain bands, not modelled text.

## Stage-5 fix round (2026-12-31, neither sculptor nor judge)

panelized walls/openings so symmetrical 3-bay south facade, central pavilion French doors, flanking 6/6 sash and dormers read; pinkish-buff granite base colour, red base band removed, west porch pyramidal roof+piers, side sash added. Plan already documented 50x38ft main + 38.5x28.5ft ell, so no shrink applied (footprint merge is terrace/porch, modelled separate).
Common: long walls/openings panelized and offset proud (triangular
shards were painter-sorted single quads), explicit documented wall
baseColorFactor via stage-5 texture. `rounds/stage-5.gltf` = candidate
(hash-verified), `render.png` faces principal facade, compared with
nomination photo. Status held, publishable false, no scores; JUDGE.md
unedited. FOOTPRINTS/GERS/anchor unchanged.

## Stage-7 fix round (2026-12-31, neither sculptor, judge, nor stage-5 fixer)

rear ell roof subordinated (eave 6.8->6.2m, ridge 10.2->9.0m, below main 7.2/10.9m; ell dormers/windows/chimneys/band lowered with it) so the cruciform main block dominates; symmetrical south 3-bay facade, pavilion French doors and dormers kept. Assumptive merged footprint remains, so held.
Common: glazing/opening planes subdivided into <=0.28m cells and offset further proud, wall panelization finer (0.6m), roof/box planes segmented, so painter-sorted renders no longer interleave wall panels through panes as shattered triangular shards; plain dark glazing and stage-5 colours kept. Verified: `uv run python sculpt.py` exit 0; `candidate.gltf` copied to `rounds/stage-7.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Stage-9 fix round (2026-12-31, neither sculptor, judge, nor stage-5/7 fixer)

random-coursed granite now reads as geometry: thin shadow course lines (0.55m spacing) proud of main/ell/pavilion walls but behind opening trim (Section 7: random-course ashlar, tooled/scored joints; stone texture + explicit pinkish-buff baseColorFactor kept); west porch roof in patina-copper accent (documented concave pyramidal copper roof) with plain inscribed-stone panel above it ('J.P.H. 1884', no text modelled); carved-lintel inset panel on pavilion. Rejected: shrinking the model -- main block 15.2x11.6m and ell 8.6x11.5m already match documented 50x38ft / 38.5x28.5ft inset in the merged footprint; the oversize is the footprint/terrace merge, not the model. Symmetrical south facade, subordinated ell and dormers/chimneys confirmed at stage-7 kept.
Verified: `rm candidate.gltf && uv run python sculpt.py` exit 0 from the building folder; `candidate.gltf` copied to `rounds/stage-9.gltf` (sha256 hash match); `render.png` re-rendered facing the facade and viewed against the nomination photo(s). Status held, publishable false, no scores set by the fix agent. JUDGE.md unchanged. FOOTPRINTS/GERS/anchor unchanged; identity flags above remain.

## Judge reviews

# JUDGE — 89000940 Druidsdream (independent critical judge, tranche W7)

Final scores: 3.5/2.5/3/2/2.5 = 2.7
Verdict: HELD
Largest discrepancy: The symmetrical three-bay south facade with central gabled pavilion and flanking sash/dormers does not read — the render is dominated by a blank side wall with only a few distorted openings.
footprintProblem: too-big

Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD. Scores in 0.5 steps, 1-5 (massing/openings/features/materials/footprint).
Evidence: README match decision/identity flags, nomination Section 7 text and main photo(s) in cache-washington-7, and render.png viewed. Identity is provisional/assumptive where the README says so; verdict follows the score bar.

## Justification
- **Massing:** 3.5 — Cruciform main block + rear ell, steep cross-gables, dormers and paired end chimneys are present, matching Section 7's 2.5-story, 50x38 ft main block and 38.5x28.5 ft north ell; proportions are bloated by the merged footprint and the pavilion projection is barely legible.
- **Openings:** 2.5 — Section 7/photo ph-01: symmetrical 3-bay south facade, central French doors on two stories, attic window, one 6/6 sash per story in each flanking bay plus a gable dormer each side. Render shows the door at the far edge, two narrow red windows on one wall and a vast blank wall; regular bays are lost and window geometry collapses into triangles.
- **Features:** 3 — Paired slender brick chimneys at gable ends, dormers, terrace/steps and a small side porch are modelled; the west 1-story porch with concave pyramidal copper roof and Adamesque piers and the carved 'DRUIDSDREAM' lintel (ph-03) are absent/plain.
- **Materials:** 2 — Documented random-coursed rough pinkish-buff granite with asphalt roof renders as flat uniform tan with a dark roof and an undocumented red-brown base band; no granite coursing or colour variation.
- **Footprint:** 2.5 — README: assumptive named-B&B match ('The Richards Bed and Breakfast'), 356.3 m2 vs documented ~278 m2 with porch/terrace merged; identity provisional, outline oversize.

## Regression / detail pass
No over-complication; instead under-modelling of the regular facade. Silhouette errors: dormers/chimneys correct in kind, but blank walls and triangular window shards make regular 6/6 sash read as irregular slits; terrace merged into massing inflates the plan.

## Concrete fixes
1. Rebuild the south elevation as an explicit symmetrical 3-bay facade: central shallow gabled pavilion, French doors both stories with iron rail, attic window, flanking 6/6 sash per story and one gable dormer per side.
2. Add the west porch (concave pyramidal copper roof, piers) and NE ell shed porch; separate terrace/steps from the building footprint volume.
3. Apply pinkish-buff granite coursing/colour variation, remove the red base band, and shrink/regularise walls toward the documented 50x38 ft + 38.5x28.5 ft plan within the footprint.
4. Replace triangular window shards with rectangular framed sash (6/6 main, 4/4 attic) on all elevations.

## Independent re-judge — stage-5
Re-judge scores: 3.5/3.5/3.5/2.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: The assumptive merged footprint (356.3 m2 vs documented ~278 m2, porch/terrace merged) still caps the model, and the rear ell roof dominates the cruciform massing.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Massing 3.5: cruciform steep cross-gabled main block plus rear ell, dormers and paired end chimneys match Section 7/photo ph-01, though ell/roof bulk is heavy. Openings 3.5: the stage-5 symmetrical south 3-bay facade now reads — central pavilion French doors on two stories with attic window, flanking sash both stories and a dormer each side — but sash/French-door panes still render as shattered triangular shards. Features 3.5: west pyramidal-roof porch with piers, terrace/steps and paired chimneys are present; carved lintel/iron rail remain token. Materials 2.5: pinkish-buff base colour and removal of the red base band are correct, but random-coursed rough granite is still flat colour with panel triangulation, no coursing. Footprint 2.5: fixer declined shrink citing documented 50x38 ft main + 38.5x28.5 ft ell, which is defensible for the modelled plan, but the anchor remains an assumptive named-B&B match with merged porch/terrace oversize, so the footprint problem persists. Regression vs stage-3: facade legibility greatly improved, no new silhouette error beyond shard glazing.

## Independent re-judge — stage-7
Re-judge scores: 4/4/3.5/2.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: The assumptive merged footprint (356.3 m2 vs documented ~278 m2, porch/terrace merged) and flat granite still cap an otherwise legible house.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-7.gltf. Massing 4: cruciform steep cross-gabled main block now dominates and the rear ell roof is visibly subordinated below the main ridge/eave, matching Section 7/photo ph-01 hierarchy. Openings 4: symmetrical south 3-bay facade, central pavilion French doors on two stories, attic window, flanking sash and dormers read; glazing shards are gone, panes are coherent dark grids. Features 3.5: paired end chimneys, dormers, terrace/steps and side porch present; carved lintel/iron rail and west pyramidal copper porch remain token/not legible. Materials 2.5: pinkish-buff tone correct but random-coursed rough granite is flat triangulated colour, no coursing. Footprint 2.5: identity remains assumptive named-B&B match with merged porch/terrace oversize. Regression vs stage-5: ell dominance and shard glazing fixed, no new silhouette error.

## Independent re-judge — stage-9
Re-judge scores: 4/4/3.5/3/2.5 = 3.4
Verdict: HELD
Largest discrepancy: The assumptive merged footprint (356.3 m2 vs documented ~278 m2, porch/terrace merged) still caps an otherwise legible granite house.
footprintProblem: too-big
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.

Justification: Candidate hash-identical to rounds/stage-9.gltf (96abc985). Own renders az0/90/180/270 vs photo ph-01/Section 7. Massing 4: cruciform steep cross-gabled main block, subordinated rear ell, dormers, paired end chimneys. Openings 4: symmetrical south 3-bay facade, central pavilion French doors both stories with rail, attic window, flanking sash, coherent glazing, no shards. Features 3.5: west porch now present with dark pyramidal roof, piers and inscribed panel above (az270), terrace/steps, carved-lintel inset; patina-copper reads near-black rather than green and lettering is a plain slot, so token. Materials 3: stage-7 flat-granite defect partly fixed — pinkish-buff tone explicit (not beige) with geometric course lines on main/ell/pavilion; courses are too regular/horizontal, reading partly as siding rather than random-coursed rough granite, no stone-size variation. Footprint 2.5: no-shrink rejection is evidence-based (modelled 50x38 ft main + 38.5x28.5 ft ell inset in merged outline; oversize is terrace/porch merge), but identity remains assumptive named-B&B match, so the cap is identity/footprint, not model. Regression vs stage-7: coursing/porch added without disturbing facade rhythm or silhouette; no blank walls or shard glazing.
