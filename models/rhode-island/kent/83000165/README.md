---
nrhp_ref: '83000165'
name: Budlong Farm
state: rhode-island
county: Kent
city: Warwick
address: 595 Buttonwoods Ave.
gers_id: 4b375408-01de-4845-9043-8b827e0b416c
overture_version: 2
status: held
lon: -71.42664201666666
lat: 41.69022808333333
eave_height_m: 3.0
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83000165.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83000165.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83000165
sculpt: sculpt.py
anchor:
  lon: -71.42664201666666
  lat: 41.69022808333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000074113a434cdb51c05af7ea3e5bd84440ef0c09ce4fdb51c03164d0645ad84440540328a14fdb51c067f393c558d844404972af824edb51c014515d0a59d844406dbe5b6a4edb51c0d980632a58d84440c7b370fe4bdb51c0c1f6ddbe58d8444074113a434cdb51c05af7ea3e5bd84440
  bbox:
  - -71.4267459
  - 41.6901906
  - -71.4265133
  - 41.6902846
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
footprint_problem: unsure-match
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
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83000165 — Budlong Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-83000165.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Early Colonial farmhouse (1700-1720 et seq.) rectangular one-and-one-half-storey gambrel-roofed timber frame, clapboard, brick centre chimney, fieldstone foundation, early-20th-c. ells east and west (photo 1 south side).
- South side five bays, central entrance sheltered by large screened porch; present main entrance asymmetrical north door. Gambrel dormers with white trim in photo, dark shingled gambrel slopes, grey clapboard gable ends.
- Outbuildings west (barns/sheds) not modelled; farmhouse only.

## Match decision

Chosen candidate 0 (4b375408) score 36.3 dist 3.7m area 136.9m2: 18.2m east-west farmhouse+ells plan, south main/east frontage + set-back west ell converges. Rejected outbuildings candidates 1-2 west/north and neighbours.
Chosen GERS 4b375408-01de-4845-9043-8b827e0b416c (Overture version 2, area 136.9m2).
Anchor = footprint ring vertex-mean (-71.42664201666666, 41.69022808333333), never the NRHP
point (-71.42670108799996, 41.69017504900006). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.0m /
   total 6.8m from documented storeys/form and photos
   (Overture height: 3.111311912536621).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 2.90; largest first: widened the screened south porch across the
main block (deck, five columns, screen panel with mullions) and added the
third south gambrel dormer. Removed internal junction-wall openings (gable
windows raised clear of ell roofs), added ell end windows, brick chimney,
fieldstone-grey foundation (split bands following the set-back west ell),
softened gambrel break (lower slope to 4.9 m) and lowered ell eaves/ridges.
Regression: plan bbox unchanged, depth +0.5 m is the documented porch;
windows/dormers regular. `rounds/stage-5.gltf` = candidate, verified with
`~/.local/bin/uv run python sculpt.py`; re-rendered `judge-render.png`.
Awaiting independent re-judge; no new score claimed, front matter unchanged.

## Judge reviews

# Judge review — 83000165 Budlong Farm

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3/3/2.5/2.5/3.5 = 2.90
Verdict: HELD
Largest discrepancy: Large screened south porch is a narrow flat slab and gambrel dormers are 2 vs 3 photographed, so south elevation identity is weak
footprintProblem: assumptive

## Per-category justification

- Massing/roof 3/5: 1.5-storey gambrel main block (steep lower roof quads + shallow upper gable) with east/west ells and centre chimney matches Section 7/photo 1 in outline. Deductions: gambrel break too abrupt/high (lower slope to 5.35 m), ells equal-height gabled blocks vs lower ells in photo, east ell full depth.
- Openings/bays 3/5: South five bays (4 windows + central door), north asymmetrical door + 2 windows, west ell 4 south windows, east ell 2 - regular. Deductions: gable-end windows modelled on internal junction walls (u 7.2 and u -0.5) where ells attach - invented openings; ell end walls blank.
- Features 2.5/5: Screened porch slab + columns + screen panel, 2 gambrel dormers, steps present. Deductions: porch narrow (u 1.8..4.9) vs large screened porch in text/photo; dormer count/profile short; centre chimney white accent not brick.
- Materials/color 2.5/5: Grey-brown clapboard wall (0.42,0.36,0.30) plausible vs dark gambrel slopes in photo, dark roof correct. Deductions: white chimney/foundation accent wrong for brick/fieldstone; gable-end grey clapboard not distinguished from shingled slopes.
- Footprint fit 3.5/5: Blocks fill L footprint bounds (u -8..10.2, v -3.8..4.7, west ell set back to v -0.9); porch projects south as documented. Plan fit good; identity assumptive.

## Identity assessment

Assumptive nearest footprint (3.7 m, score 36.3) convergent: 18.2 m farmhouse+ells plan, south frontage + set-back west ell; outbuildings west rejected/not modelled. Identity provisional, not contradicted.

## Regression/detail check

No bay-rhythm regression; dormers regular. Internal junction windows are added complexity without evidence - remove. Chimney silhouette correct (colour wrong), no spire/finial confusion.

## Concrete fix instructions (fix round)

1. Widen screened porch to documented large porch; add third south gambrel dormer matching photo.
2. Remove internal junction-wall windows; add ell end-wall windows.
3. Brick chimney, fieldstone foundation; soften gambrel break profile.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Screened porch screen is a solid trim panel rather than
a screened opening, and the gambrel break remains abrupt
footprintProblem: assumptive

- Massing/roof 3.5/5: 1.5-storey gambrel main block with softened break
  (lower slope to 4.9 m), east/west ells lowered (eave 2.6 m), centre chimney;
  outline matches Section 7/photo 1.
- Openings/bays 3.5/5: South five bays, north asymmetrical door + 2 windows,
  ell south/end windows; internal junction-wall openings removed, gable
  windows raised clear of ell roofs. Rhythm regular.
- Features 3.5/5: Large screened south porch across the main block (deck,
  five columns, screen panel with mullions) and third south gambrel dormer
  added, so south elevation identity now reads. Solid screen is the deduction.
- Materials/color 3.5/5: Grey-brown clapboard, dark gambrel slopes/roof, brick
  chimney, fieldstone-grey foundation in split bands following the set-back
  west ell. Gable-end material not distinguished from slopes.
- Footprint fit 3.5/5: All wall rectangles 100% inside the L footprint;
  porch projects south as documented. Identity assumptive but convergent.
- Regression/detail: Plan bbox unchanged, depth +0.51 m is the documented
  porch; windows/dormers regular, no invented silhouette detail, chimney
  silhouette correct.
