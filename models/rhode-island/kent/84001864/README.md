---
nrhp_ref: '84001864'
name: Knight Estate
state: rhode-island
county: Kent
city: Warwick
address: 486 East Ave.
gers_id: e75ac35d-5c46-4c19-9208-f4635e07549a
overture_version: 2
status: held
lon: -71.48078644
lat: 41.71726633
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001864.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001864.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001864
sculpt: sculpt.py
anchor:
  lon: -71.48078644
  lat: 41.71726633
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000c09fd0a1c2de51c0e7cd97cdd2db44400c8a308fc6de51c082d4dcc0d3db4440e8829fddc6de51c0833c71efd0db444053dd6d28c6de51c04852d2c3d0db444029bae46ec6de51c0f6173037cedb4440bf203361c5de51c0317898f6cddb44409beb8f8bc5de51c0d97a8670ccdb4440788b76cbc4de51c04a928c41ccdb4440dd6a8c8cc4de51c007b13385cedb4440b41f2922c3de51c091dcf52dcedb4440c09fd0a1c2de51c0e7cd97cdd2db4440
  bbox:
  - -71.4808878
  - 41.7171709
  - -71.4806294
  - 41.7173997
publishable: false
held_reason: assumptive/reassigned/merged-or-partial-complex identity per README match
  decision; ships held with quality noted
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: assumptive/reassigned/merged-or-partial-complex identity per README
    match decision; ships held with quality noted
  sculptor_agent: ce5584a3-10fa-4059-a2ae-4a1535f0b721
  judge_agent: 4b26c7ad-2bae-4227-8160-356a2f4b1fab
  fix_agent: effee8a4-2df9-4189-899c-ff8f512ba226
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: one-of-several
---

# 84001864 — Knight Estate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Knight Estate main house ca.1830 transitional Federal/Greek Revival, large rectangular 2.5-story wood, stone foundation, monitor-on-hip roof with balustrades, rear south wing (W early + E 1920s dining), paired brick interior chimneys main + brick end chimney rear wing, Ionic portico with roof balustrade, Ionic side porches with balustrades (1920s), quoins/dentil cornices, symmetrical five-bay north facade. Photo ph-01 NW view: white siding, dark shutters, side porch right, monitor. Outbuildings/water tower not modelled (matched main house only).

## Match decision

Reassigned within polygon-overlap tie (all score30): chosen e75ac35d area336.9 dist115.1m from estate point, polygon-overlap 1.00; centroid (41.71730,-71.48076) converges with published main-house coordinates 41.717372,-71.480768 and plan (20.2m N block incl. side porches + south rear wing) matches text. Rejected 287955e5 (452.1m2 W complex/outbuildings), f02106a4 (100.8m2 long low S building), a7126ec8 (102.4m2). Identity: confident main house, complex estate.
Chosen GERS e75ac35d-5c46-4c19-9208-f4635e07549a (Overture version 2, score 30.0,
dist 115.1m, area 336.9m2). Anchor = footprint ring vertex-mean
(-71.48078644, 41.71726633), never the NRHP point (-71.4811900332144, 41.71840906205558).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/monitor top 10.6m from 2.5 stories + monitor in photo; Overture h6.76 close to eave.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is a plain band, not modelled text.

5. Stage-5 fix (judge HELD 3.30): rear wing refit to footprint — SW notch cut (north wing u-5.5..3.7/v-4.9..4.2, south wing u-0.2..3.7/v-10.1..-4.9), roofs lowered (eaves 5.4/5.0 m); east middle block (u3.7..11.0, v-2.4..4.2) modelled as two-story dining wing with south/east windows; main east French doors + upper windows, west semi-hexagonal bay + windows, glazed side-porch bands with mullions, rear south upper windows, monitor side windows; accent brick/stone, glass/shutters dark. Regression check: north five-bay facade, monitor, portico/porches, balustrades and quoins unchanged; regular window rhythm kept. Candidate = rounds/stage-5.gltf, rebuilt exit 0 and rendered; awaiting re-judge.

## Judge reviews

# Judge review — 84001864 Knight Estate

Independent critical judge (did not sculpt). Scored against nomination
Section 7 + Photos in cache-kent-6 (ph-01 exterior facing southeasterly;
ph-02 caption, ph-03 interior stair), README, `sculpt.py`, and
`judge-render.png` rendered from `candidate.gltf` (= `rounds/stage-3.gltf`,
md5 identical) with `pipeline/render_gltf_png.py`. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Category order: massing/roof,
openings/bays, features, materials/color, footprint fit.

Final scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: The rear wing is a full rectangle that overfills the footprint's southwest notch and underfills its east middle block, and the main block's east/west walls behind the side porches are blank
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: Large 2.5-story main block (u -7.2..7.2, v 4.2..13.5,
  eave 7.0 m) with hip roof and monitor (to 10.6 m), side porches and rear
  south wing match the transitional Federal/Greek Revival description and
  ph-01. Deductions: rear wing (eave 6.2 m, hip ridge 8.2 m) is nearly as
  tall as the main block and reads as a second main block in the render;
  monitor reads as a slab because its walls start at 8.6 m inside the hip.
- Openings/bays 3/5: North facade is a correct symmetrical five bays on both
  floors with central door, shutters and three monitor windows; rear wing
  sides have four bays on both floors. Deductions: main east/west walls have
  no windows or French doors behind the side porches (ph-01 shows a glazed
  side porch and fenestrated wall); rear-wing south end has only three
  first-floor windows and no upper windows; monitor sides are blank.
- Features 3.5/5: Ionic portico and side porches on columns, roof balustrades
  on main/porch/portico roofs, quoin corner blocks, dentil band and three
  chimneys are present. Deductions: side porches are open column sheds, not
  the glazed Ionic porches photographed; no semi-hexagonal west bay; dentils
  are a plain band; columns are plain cylinders with no capitals.
- Materials/color 3.5/5: White siding, dark roof and dark shutters match
  ph-01. Deduction: chimneys and stone foundation band use near-black accent
  (0.18,0.18,0.18) instead of brick/stone.
- Footprint fit 3/5: Footprint (u -9.1..11.1, v -10.1..13.5, u at -9 deg)
  is only partly followed: model rear wing (u -5.5..3.7, v -10.1..4.2)
  overfills the footprint notch at u -5.5..-0.2, v -10.1..-4.9, while the
  footprint's east middle block (u 3.7..11.0, v -2.4..4.2) is only a porch
  deck. Portico extends to v 15.0, beyond the footprint north face v 13.5
  (acceptable as a porch, noted).

## Identity assessment

Reassigned within a polygon-overlap tie, but identity is confident: chosen
footprint centroid converges with published main-house coordinates and its
plan (north block with side porches + south rear wing) matches the text;
rejected candidates are estate outbuildings. Outbuildings/water tower are
correctly flagged and not modelled — this is a main-house model of an estate
listing, not a wrong-footprint model.

## Regression/detail check

Stage 1 massing -> stage 2 openings/porches/chimneys -> stage 3
shutters/rails/quoins: no regression; window rhythm stays regular, added
complexity (balustrades, shutters) is evidence-based. Silhouette: monitor and
chimneys present, no spire/finial confusion.

## Concrete fix instructions (fix round)

1. Refit the rear wing to the footprint: cut the southwest notch
   (u -5.5..-0.2, v -10.1..-4.9) and model the east middle block
   (u 3.7..11.0, v -2.4..4.2) at its proper height/form.
2. Fenestrate main east/west walls (French doors east, semi-hexagonal bay
   west) and glaze the side porches; add rear-wing south upper windows and
   monitor side windows.
3. Lower the rear-wing roof, and recolour chimneys/foundation to brick/stone.


## Re-judge — stage-5 (independent, did not sculpt)

Scored against prior JUDGE/README/`sculpt.py`, cache-kent-6 nomination
text/photos (84001880 text-only), `judge-render.png` (stage-3) and
`render.png` (stage-5; candidate.gltf md5 = rounds/stage-5.gltf).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Category
order: massing/roof, openings/bays, features, materials/color, footprint fit.

Re-judge scores: 3.5/3.5/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: Rear and east dining wings' broad hip roofs still compete with the main block and the monitor reads as a slab; glazed side porch reads as a dark void
footprintProblem: partial

Massing/roof 3.5: SW notch cut, rear roofs lowered, east middle block modelled; wings still bulky. Openings 3.5: east French doors/upper windows, west bay, rear south upper and monitor side windows added. Features 3.5: glazed porches, semi-hexagonal bay, portico/balustrades/quoins; plain columns/no capitals. Materials 4: white siding/dark roof/shutters with brick/stone accent. Footprint 3.5: notch and east block now followed; east wing form/height is inference within footprint. Regression: no regression; north five-bay facade, monitor and regular rhythm retained.
