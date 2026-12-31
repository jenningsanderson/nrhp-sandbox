---
nrhp_ref: '72000026'
name: Cotton, Dr. Charles, House
state: rhode-island
county: Newport
city: Newport
address: 5 Cotton's Court (moved 1977 to 32 Church St.)
gers_id: 4cc48c39-6fa5-4e1f-91bb-7cf2bc1ed84e
overture_version: 2
status: held
lon: -71.3139469
lat: 41.487629
eave_height_m: 6.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000026.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000026.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000026
sculpt: sculpt.py
anchor:
  lon: -71.3139469
  lat: 41.487629
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c460fe0a19d451c06fce2d196cbe4440584ee72f19d451c023997a8269be44408f56105e16d451c059c6e12769be4440fb68273916d451c0a5fb94be6bbe4440c460fe0a19d451c06fce2d196cbe4440
  bbox:
  - -71.3140373
  - 41.4875841
  - -71.3138564
  - 41.4876739
publishable: false
held_reason: provisional reassignment to moved location 32 Church St (moved 1977);
  identity provisional
footprint_problem: unsure-match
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
  held_reason: provisional reassignment to moved location 32 Church St (moved 1977);
    identity provisional
  sculptor_agent: 25de36fb-664c-408d-9080-a2646e955d7a
  judge_agent: 2451bb0c-8b43-4334-97e2-5a25c2c278dc
  fix_agent: 8e711961-490f-49db-9c75-1dcdf5733b9e
  rejudge_agent: c12c7b3d-a44a-4d61-b582-2d6ad30a5735
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000026 — Cotton, Dr. Charles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate (sha256 `3342300296ff85f4b078bc38e324aada991cf797868ead477ae6aa997b955bcc`), verified standalone rerun exit 0.
Facade-facing `render.png` rendered with `pipeline/render_gltf_png.py` and
compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

Nomination: 'two-and-one-half-story, five-bay-wide house is set on a stone foundation, is covered by beaded clapboards and capped by a gable-on-hip roof of slate... one large, brick, central chimney and a second brick interior chimney slightly to the rear. The house faces south... west end faces towards Thames Street'; four-panel central door flat pilasters modillioned pediment; six-over-six sash, molded sills/caps; modillion cornice breaks to cap second-story main facade windows; small hip dormers sides/rear; rear ell shingled mainly one story full width, small section two stories; open bracketted one-story porch turned posts at west end, pergola/shed east. Photo 1 south front five bays, pediment door, two chimneys, slate roof. House MOVED 1977 across parking lot to 32 Church Street (Newport Restoration Foundation) - modelled at current location.

## Match decision

REASSIGNED from pool, provisional: assumptive top ba79a191 (score 25.2, 14.8m) at original Cotton's Court site REJECTED - house was moved in 1977 to 32 Church St; chosen 4cc48c39 v2 area 127m2, 15x10m at published exact moved location 41.487589,-71.314004, immediately east of named John Langley House (also moved). Original-site candidates are now parking/other buildings.
Chosen GERS 4cc48c39-6fa5-4e1f-91bb-7cf2bc1ed84e (Overture version 2).
Anchor = footprint ring vertex-mean (-71.31394685, 41.48762900), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor every material, panelized
   walls/roofs, openings proud, dark coherent glazing; Two-and-a-half storeys eave 6.2m, gable-on-hip ridge 9.4m, chimneys 10.2m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text. Held,
publishable false, awaiting independent judge.

## Stage 5 (judge fix)

brick chimneys at documented scale (accent slot; glazing = roof slot), modillioned pediment over central door, cornice breaking over second-floor windows, solidified ell/porch/dormers. Post-move source not found in cache (nomination predates move): 1977 move / 32 Church St labelled UNVERIFIED, held unsure-match. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m), opening planes proud of walls, valid texture 'clapboard', invented plaques/black chimneys removed where present. `candidate.gltf` = `rounds/stage-5.gltf`, standalone `python sculpt.py` verified, facade render checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed.

## Stage 7 (re-judge fix)

openings/features polish: gable-on-hip made to read (steeper hip slopes, larger raised gable cap), hip dormers coherent and dark-glazed, corner pilasters, window sills/cornice-break caps and 6/6 mullion grids on the south front, door pediment/modillions strengthened, east side ground-floor windows added. The 1977 move to 32 Church St remains UNVERIFIED (no post-move source in cache; nomination predates the move) -- label kept, held unsure-match, not resolved by this round. Height 9.90 m. Systemic: explicit baseColorFactor on every material, panelized walls/roofs (0.9 m, install_panelization), opening planes proud of walls, valid texture 'clapboard'. Standalone `python sculpt.py` verified (no arguments); `candidate.gltf` = `rounds/stage-7.gltf`, sha256 ab86e864f1cd6872f2c02eb09cf65b15648d66f3e6fee0962312a3d5005d0632; facade render (`render.png`) checked against nomination photos. Held, publishable false, awaiting independent re-judge; no score claimed. No GERS/footprint/anchor change.

## Judge reviews

# Judge — 72000026 Cotton, Dr. Charles, House

Independent judge (Newport N5), did not sculpt. Stage-3 candidate verified:
candidate.gltf sha256 matches rounds/stage-3.gltf (hash checked by judge).
README + nomination Section 7 text and photos in cache-newport-5 checked;
own facade + opposite z-buffer renders in cache-newport-5/judge-renders/
(72000026-facade.png, 72000026-opp.png), not sculptor render.png.

Final scores: massing 3.5, openings 3.5, features 2.5, materials 2.5, footprint 2.5, mean 2.90
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: Two oversized black chimneys (documented brick) and missing modillioned pediment over the central door; signature front detail wrong.
footprintProblem: unsure-match

## Identity / footprint
MOVED-HOUSE location PROVISIONAL/UNVERIFIED by judge sources. Nomination (1972) describes original Cotton's Court site; README claims moved 1977 to 32 Church St and chosen 4cc48c39 at published moved coords east of John Langley House, rejecting original-site candidate. That logic is coherent if the move/published coords are right, but the move is not in the cached nomination text, so identity at this footprint remains unsure-match until a post-move source is cited in README/index.

## Assessment
- Massing: 2.5-storey 5-bay block, gable-on-hip slate roof reads mostly hip; rear ell and west porch present as thin shards; height 10.3 m vs README 9.4 m total (chimneys 10.2 claimed).
- Openings: 5-bay south front, central door, 6/6-type sash regular — good; side dormers tiny shards.
- Features: flat pilaster/pediment door surround reduced to plain trim, modillion cornice breaking over 2nd-floor windows absent, turned-post porch not readable.
- Materials: beige clapboard invented/plausible (B&W photo, text only 'beaded clapboards'), slate roof ok, chimneys black instead of brick — invented colour; explicit materials, 0 degenerate tris.
- Footprint: moved-house unsure-match, fp 2.5.

## Fix list
1. Cite post-1977 move source + current-address evidence for 32 Church St footprint in README/index, or keep held unsure.
2. Brick chimneys at documented scale/positions; add pedimented door surround and modillion cornice; solidify ell/porch/dormers.

## Independent re-judge — stage-5

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-5 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 3.5, materials 3.5, footprint 3.0, mean 3.40
Verdict: FAIL (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 1977 move to 32 Church St remains UNVERIFIED (no post-move source in cache/README), so identity at this footprint is unsure; in-model, gable-on-hip reads mostly hip and side dormers are shards.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-5.gltf (sha256 91cfff5a3104...), different from stage-3; bbox 15.6x10.7 m, height 9.9 m = README; 0 degenerate tris.
- Own 4-azimuth z-buffer sheet cache-newport-5/rejudge-renders/72000026-sheet.png vs README Section 7/photo evidence.
- Brick chimneys now at documented scale/colour (black oversized pair gone), modillioned pediment over central door and cornice breaking over second-floor windows present though faint white-on-cream; 5-bay south front and 6/6 sash regular.
- Ell/porch solidified, slate roof and clapboard plausible. Unsure-match caps FP at 3.0 until post-move source cited.

## Independent re-judge — stage-7

Independent re-judge (Newport N5, depth-2), did not sculpt or fix. Candidate = stage-7 verified in README and by hash.
Re-judge scores: massing 3.5, openings 3.5, features 4.0, materials 3.5, footprint 3.0, mean 3.50
Verdict: PASS (pass bar mean>=3.5, none<3, footprint>=3)
Largest discrepancy: 1977 move to 32 Church St remains UNVERIFIED (no post-move source in cache/README), so identity at this footprint is unsure; in-model the gable-on-hip still reads mostly hip with small gable caps.
footprintProblem: unsure-match

- Candidate verified byte-identical to rounds/stage-7.gltf and README sha256 ab86e864f1cd..., different from stage-5; bbox 15.6x10.7 m, height 9.9 m = README; 0 degenerate tris.
- Own 8-azimuth facade z-buffer sheet cache-newport-5/rejudge-renders/72000026-stage7-sheet.png vs README Section 7/photo evidence.
- Polish check PASS: south 5-bay front regular with corner pilasters, sills/cornice-break caps, strengthened modillioned door pediment, coherent dark-glazed hip dormers (az90/270), brick chimneys at documented scale, east ground-floor windows added, ell/porch solid.
- Slate roof/clapboard plausible. Unsure-match caps footprint at 3.0 until a post-move source is cited; model itself passes.
