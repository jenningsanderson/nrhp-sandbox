---
nrhp_ref: '83003204'
name: Waybury Inn
state: vermont
county: Addison
city: East Middlebury
address: VT 125
gers_id: ed756c34-18e7-48ef-9651-e4db6944610d
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Shrunk main/ell
  partitions, open five-bay chamfered-post porch with enclosed west bays and trapezoidal bay-window prism
  fix the stage-3 overwhelming-partition/solid-porch/pyramid discrepancy; still held because modelled
  walls still strain the 763m2 merged footprint (fit 2.0), porch posts/rail read thin, and six-bay facades
  remain sparse.
lon: -73.09219279166666
lat: 43.97175814166667
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83003204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83003204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83003204
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Shrunk main/ell
    partitions, open five-bay chamfered-post porch with enclosed west bays and trapezoidal bay-window
    prism fix the stage-3 overwhelming-partition/solid-porch/pyramid discrepancy; still held because modelled
    walls still strain the 763m2 merged footprint (fit 2.0), porch posts/rail read thin, and six-bay facades
    remain sparse.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
footprint_problem: merged inn complex footprint 763m2; main+ell partition inferred
sculpt: sculpt.py
anchor:
  lon: -73.09219279166666
  lat: 43.97175814166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000fb39aa3fe74552c07da2fcee67fc4540054f2157ea4552c0a76329ed68fc45405e66d828eb4552c009c6c1a563fc454071506793e84552c0f16f86d162fc454054ad8559e84552c0a975d14664fc454037894160e54552c07aafb55263fc454025bcf37ae64552c0f5fd2f325cfc4540c7a82160e34552c0377d2c335bfc4540508fc8d2e24552c0ed3488c55efc454009ddcab7e34552c017105a0f5ffc4540b6ca02dce24552c0a3cc069964fc45408f55a588e74552c0ea8c391966fc4540fb39aa3fe74552c07da2fcee67fc4540
  bbox:
  - -73.092478
  - 43.9715332
  - -73.0919692
  - 43.9719521
publishable: false
---

# 83003204 — Waybury Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Waybury Inn c.1810 tavern + c.1867 large north ell: 2.5-story wood-frame clapboard, slate gable roofs, chamfered-post porch spans main south facade and west gable (Sec.7).
- Main south eaves facade six bays, pedimented east/west gables, 6/6 sash, trapezoidal bay window east, secondary entrance with fluted pilasters/broken pediment.
- North ell six bays, former ballroom second story, shed vestibule east, 1961 pavilion west. Footprint merges all.

## Match decision

confident (named Waybury Inn, score 41.8, 23.2m). Chosen ed756c34-18e7-48ef-9651-e4db6944610d score 41.8, dist 23.2m,
area 763.3m2, Overture height 10.2, name 'Waybury Inn',
evidence ['dist 23.2m', "name-sim 1.00 'Waybury Inn'"]. Anchor = footprint ring vertex-mean
(-73.09219279166666, 43.97175814166667), never the NRHP point [-73.09274482699993, 43.971887706000075].
Footprint problem: merged inn complex footprint 763m2; main+ell partition inferred.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 9.8m from 2.5 stories; Overture height 10.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 1.5). Identity: confident (named Waybury Inn, score 41.8, 23.2m).
Largest discrepancy: Main and ell partitions (31.6m and 38.9m long, walls area about twice the 763m2 footprint) overwhelm the inn; chamfered-post porch is a solid box with no open five bays/enclosed west bays, trapezoidal bay window is a pyramid, and six-bay facades/pedimented gables barely read.

Stage-5 changes, addressing that discrepancy first: Main and ell partitions shrunk so modelled walls no longer overwhelm the 763 m2 merged footprint (main 24x11 m, ell 14x20 m); solid porch box replaced by an open five-bay chamfered-post porch with enclosed west bays, rail and roof; pyramid replaced by a trapezoidal bay-window prism with sash; pedimented gable triangles added so the six-bay facades read.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
