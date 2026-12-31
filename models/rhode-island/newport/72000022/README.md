---
nrhp_ref: '72000022'
name: Bell, Isaac, House
state: rhode-island
county: Newport
city: Newport
address: 70 Perry St.
gers_id: 3c6a3857-bae7-4a80-889d-4a3612c313a0
overture_version: 3
status: finished
lon: -71.3091891
lat: 41.4794402
eave_height_m: 9.2
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000022
sculpt: sculpt.py
anchor:
  lon: -71.3091891
  lat: 41.4794402
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000270000002f2f6585c7d351c0064f7c105dbd4440f344c659c7d351c0641d33f55fbd444082a3891cc7d351c0e19a3bfa5fbd4440ca24d9d9c6d351c04c37894160bd444065bb8cacc6d351c04cc1bfad60bd444029ffffa4c6d351c0933f733161bd44405fb69db6c6d351c033c170ae61bd4440a6d82cf2c6d351c0d4145c0762bd44407cb5a338c7d351c02741c92e62bd4440fe9e58a7cad351c0cec7b5a162bd4440a484059ccad351c086e7a56263bd4440f793313eccd351c0e54b039a63bd4440919d126bccd351c04089cf9d60bd444033e02c25cbd351c0995e077360bd4440d4d7f335cbd351c02eae4c535fbd4440f2c28cdfcad351c0a0f364485fbd4440a4f732f6cad351c0dcb529c35dbd4440b0462c18cbd351c0593332c85dbd4440094a7611cbd351c06bfa473a5ebd4440628f3f07ccd351c0172aff5a5ebd44408609fe12ccd351c0b80d59935dbd4440fd0eeac7cbd351c0be1248895dbd44402daa8fd1cbd351c048e2e5e95cbd4440b63176c2cbd351c00092448a5cbd4440a4c68498cbd351c05a396a3b5cbd4440c2c82654cbd351c00c12ec095cbd444021a34d1fcbd351c0d1cb28965bbd4440d408a293cad351c09c148b845bbd44403feda64acad351c0366387e75bbd44400a360939cad351c09c429da85bbd444075482014cad351c0e3daf5775bbd4440ce1d58e9c9d351c0b328475c5bbd444087b6ad77c9d351c03cb02d4d5bbd44408d8d8a49c9d351c042e32e675bbd44406f01b221c9d351c0544e20915bbd4440d50eda06c9d351c09038bfbc5bbd444041b4fbfac6d351c0e3daf5775bbd44408e7f55e4c6d351c07d9983fb5cbd44402f2f6585c7d351c0064f7c105dbd4440
  bbox:
  - -71.3093517
  - 41.4793488
  - -71.3089993
  - 41.4796021
publishable: true
held_reason: null
footprint_problem: one-of-several
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 950b0bd7-32e3-490a-a831-62f2e515bbac
  rejudge_agent: 5fcb081e-f351-4db3-9cac-6c821e17e44b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000022 — Bell, Isaac, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `9c8dec145d76209a819a61ad0c71ec79295e7ab325c8c47b4a46462804f94f5c`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 1882-83 McKim, Mead & White, 'three-storey, gabled structure of wooden balloon-frame construction upon a stone basement. Its first floor is faced in brick, while the upper wall surfaces, and sloping roofs were covered by shingles'; fronts east to Bellevue Ave with major porches, entrance south Perry St; 'east front features two large, windowed third-storey gables side by side above a range of seven windows and a south-eastern corner oriel... first floor three large windows and one wide triple window, floor-length; porch across front railed in brick; north-east corner porch rounded projection with second-storey steep-roofed porch railed in shingles; south-east rectangular gabled projection... slender, tapered columns of bamboo-like form; very tall irregularly-placed chimneys; small-paned (20 over 20) third-floor windows with wooden lunettes'. SW bay contains almost semicircular study. Photo 1 confirms shingle gables, round bay, conical porch roof, wraparound porch columns, tall chimney. NOTE shared footprint: 97001276 Bell, Isaac, Jr., House, same address 70 Perry St, same GERS/footprint - same building may serve both refs; sculpted here on 72000022 evidence alone.

## Match decision

Chosen 3c6a3857 v3 score 107.2 point-in-footprint named 'Isaac Bell House', area 560.3m2, 29.4x28.0m incl porches. Shared with 97001276 (same address/footprint) - flagged, not resolved here.
Chosen GERS 3c6a3857-bae7-4a80-889d-4a3612c313a0 (Overture version 3).
Anchor = footprint ring vertex-mean (-71.30918914, 41.47944017), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Three storeys eave 9.2m, gables to 14.2m, tall chimneys 15m; Overture h6.1 rejected as porch/mean.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

open columned porches replace the solid podium (thin deck, brick railing, slender bamboo-like columns, steps); NE rounded porch/SW semicircular study/SE gabled porch at documented scale; shingle-vs-brick contrast sharpened, small-pane mullions added. Shared GERS with 97001276 kept flagged, unresolved. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'clapboard', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

brick tone muted/desaturated (trim slot 0.52,0.30,0.22 to 0.55,0.42,0.33); first-floor brick band made flush (offset 0.03) with a shingle water-table above, so floor-length openings sit proud of it -- brick-faced storey, not a solid podium (basement band likewise flush). NE rounded porch shrunk to documented scale (upper radius 2.42 m to 1.85 m, cone radius 2.15 m, centre pulled in). Porches open: raised thin deck on brick piers, lower brick railing with coping, slender columns. 20-over-20 mullion grids and larger lunettes with mullions added. Shared GERS with 97001276 kept flagged, unresolved. Height 15.20 m. 4 degenerate tris from the shared arch helper, pre-existing. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 8cc516df6934e14136c0f0d43322aba8992a9de929978e210792770db543ae74; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Stage 9 (re-judge fix)

material contrast separated: pale warm shingle walls (0.64,0.55,0.42), much darker shingle roofs (0.29,0.26,0.23), muted red-brown brick first floor/chimneys (trim 0.55,0.37,0.28), near-black glazing. 20-over-20 panes read: mullions thickened to 0.09 m and proud, lunette mullions likewise, muntin crosses added to the seven-window range. SW semicircular study glazed/detail: windows on true tangent planes at five angles on both floors, stone basement ring, brick first-floor ring, shingle water-table and eave rings under the cone -- not a blank silo; NE turret windows also tangent-corrected. Shared GERS with 97001276 kept flagged, unresolved. Bbox 27.4x24.7 m, height 15.20 m. 4 degenerate tris from the shared arch helper, pre-existing. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-9.gltf`, sha256 6121c448ac82f8c0aa528ab7912a5a196b0bc25544c177aea44385c192b4da08; facade render (`render.png`) and 8-azimuth sheet in cache-newport-5 checked against nomination photos/README evidence. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000022 Bell, Isaac, House

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000022-facade.png, 72000022-opp.png), not sculptor render.png.

Final scores: massing 3.0, openings 3.0, features 2.5, materials 3.0, footprint 3.0, mean 2.90
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Wraparound/east porches are modelled as a solid brick podium wall — the open porch with slender bamboo-like columns, brick railing and steps that define the east front is absent.
footprintProblem: one-of-several

## Identity / footprint
Named identity strong (score 107, 'Isaac Bell House', 70 Perry St) BUT shared GERS/footprint with 97001276 Bell, Isaac, Jr., House at same address. Duplicate/shared GERS unresolved: no county index.yaml yet and no 97001276 directory, so both refs must not ship as separate models on this GERS; group/resolve in index. Judged here on 72000022 evidence alone. One-of-several.

## Assessment
- Massing: 3-storey gabled shingle mass, two east third-storey gables, tall chimneys (15.2 m bbox) present; plan bbox 31.3x23.4 m incl porches.
- Openings: grouped east windows, lunettes over third-floor windows suggested; 20-over-20 small panes and floor-length first-floor windows not readable; south entrance not clear.
- Features: conical turret-like projections at both corners overstate NE rounded porch / SW semicircular study into silos; oriel, bamboo columns, porch roofs/railings missing or shard-like.
- Materials: brick first floor vs weathered shingle upper/roof distinction present but muddy brown-on-brown; explicit colours, no blank material; 4 degenerate tris.
- Footprint: named but shared/duplicate GERS, fp capped 3.

## Fix list
1. Resolve shared GERS with 97001276 in index (grouped refs, one model) before publishing either.
2. Open the porches: columns, railing, porch roof, steps; reduce corner projections to documented rounded porch/study forms.
3. Sharpen shingle vs brick contrast and small-paned sash grids.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.0, features 3.5, materials 3.0, footprint 3.0, mean 3.20
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Open porches are present but the saturated red brick first-floor band still reads as a solid podium wrapping the house, and the NE rounded porch remains an oversized conical turret/silo; 20-over-20 panes and lunettes do not read.
footprintProblem: one-of-several

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 a8fbbf426c26...), different from stage-3; bbox 28.9x24.7 m, height 15.2 m = README; 4 degenerate tris.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000022-sheet.png vs README Section 7/photo evidence.
- Porch fix verified: thin deck, slender columns, railing and steps replace solid podium on east/south-east; SE gabled porch, SW semicircular study, two third-storey gables, tall chimneys present.
- Shingle-vs-brick contrast sharpened but brick/chimneys over-saturated red; grouped windows present, small-pane mullions coarse. Shared GERS with 97001276 unresolved = one-of-several, FP capped 3.0; do not ship both refs on this GERS.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.0, footprint 3.0, mean 3.30
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Materials remain near-monochrome taupe/brown: shingle walls, shingle roofs and chimneys barely separate, the muted brick band is weak contrast, and 20-over-20 panes still do not read; SW semicircular study remains a blank silo in rear azimuths.
footprintProblem: one-of-several

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 8cc516df6934..., different from stage-5; bbox 27.6x24.7 m, height 15.2 m = README; 4 degenerate tris remain.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000022-stage7-sheet.png vs README Section 7/photo evidence.
- Band/turret/porches check PASS: first-floor brick band flush and muted with water-table (brick-faced storey, not podium), NE rounded porch shrunk to documented scale, open porches with thin deck/slender columns/railing/steps on east and south-east, two third-storey gables with lunettes now reading (az90), tall chimneys, SE gabled porch.
- Shared GERS with 97001276 unresolved = one-of-several, footprint capped 3.0; do not ship both refs on this GERS.

## Independent re-judge — stage-9

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-9 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 20-over-20 small panes still read as coarse mullion grids rather than fine small-paned sash, and the brick first floor remains a heavy band in rear azimuths; shared footprint with 97001276 unresolved.
footprintProblem: one-of-several

- Candidate verified byte-identical to rounds/stage-9.gltf and README sha256 6121c448ac82...; bbox 27.4x24.7 m, height 15.20 m; 4 pre-existing degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000022-stage9-own-sheet.png vs README Section 7/photo evidence.
- Contrast/panes/study check PASS overall: pale warm shingle walls now separate clearly from much darker shingle roofs and muted red-brown brick first floor/chimneys, lunettes and thickened proud mullions read, SW semicircular study is glazed on tangent planes both floors with basement/brick/water-table/eave rings (not a blank silo), open columned porches, twin windowed gables, seven-window range and tall chimneys match evidence.
