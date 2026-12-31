---
nrhp_ref: '83004228'
name: Goodrich Memorial Library
state: vermont
county: Orleans
city: Newport
address: Main and Field St.
gers_id: bb82330e-bd26-438b-8b9b-824eb486228d
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stage-5 rear/tower
  fixes land, but the new semicircular disc window and patterned-brick checker band are misplaced between/below
  the pavilion second-floor pair (disc at 5.7-6.7 m, band at 5.05-5.42 m) instead of the semicircular
  muntin window in the modillioned pediment tympanum above a patterned band rising through the eaves;
  radiating voussoirs/dated imposts and corbelled eaves remain plain, and the west pavilion is still a
  thin slab with one arch window (no small high first-floor pair, narrow side windows or three-window
  stack grouping).
lon: -72.21021232105262
lat: 44.93578488421053
eave_height_m: 8.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004228
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Stage-5 rear/tower
    fixes land, but the new semicircular disc window and patterned-brick checker band are misplaced between/below
    the pavilion second-floor pair (disc at 5.7-6.7 m, band at 5.05-5.42 m) instead of the semicircular
    muntin window in the modillioned pediment tympanum above a patterned band rising through the eaves;
    radiating voussoirs/dated imposts and corbelled eaves remain plain, and the west pavilion is still
    a thin slab with one arch window (no small high first-floor pair, narrow side windows or three-window
    stack grouping).
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
footprint_problem: 'reassigned: NRHP point falls in unnamed neighbour 65fece56 east; chosen named footprint
  bb82330e includes tower/pavilion plan'
sculpt: sculpt.py
anchor:
  lon: -72.21021232105262
  lat: 44.93578488421053
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000014000000a60a4625750d52c0a46dfc89ca774640dc792cc7750d52c04be07b24ca7746407786a92d750d52c0ed53443cc8774640bea83869750d52c0c3a68416c8774640713c9f01750d52c0710a86cec6774640ac9c07c1740d52c059f6c9f6c6774640b933b852740d52c07da4d299c57746403b12d495740d52c0d7790a6fc57746403b12d495740d52c0248d1bc8c47746403095c84f740d52c02403e55bc4774640a783abf2730d52c0e9184630c4774640002bd1a3730d52c0d1048a58c47746401e447c71730d52c018552bb8c477464014fe56fc700d52c0eecf4543c67746409002fa33720d52c0e09f5225ca774640011764cb720d52c0922ae510cc774640d738f647730d52c0ebd10ac2cb77464095bc9580730d52c0ebb76576cc774640ee2cd560750d52c09e4e6848cb774640a60a4625750d52c0a46dfc89ca774640
  bbox:
  - -72.2103136
  - 44.9356747
  - -72.2100211
  - 44.9359272
publishable: false
---

# 83004228 — Goodrich Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (fix round after the independent
judge held stage 3 — see `JUDGE.md`). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and byte-identical
`candidate.gltf`/`rounds/stage-5.gltf` on 2026-12-30. Rendered to
`render.png` with `pipeline/render_gltf_png.py`. **Sculptor fix only —
awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- 3x3-bay 2.5-story hip-roofed brick Queen Anne-Romanesque library, prominent round corner tower, projecting central pavilions front (south) and west, granite foundation/watertable/stringcourses.
- Entrance in central pavilion recessed behind round granite arch with radiating voussoirs and dated imposts, Goodrich Memorial plaque, patterned brick band and semicircular window above.
- Tower band of 1/1 windows each floor between granite stringcourses, polygonal brick band and bracketed cornice below polygonal roof; rear ten tall narrow first-floor windows, five-bay second floor. Photos front/tower and rear.

## Match decision

Chosen bb82330e score40.7 name-sim 1.00 dist24.3m; rejected point-in 65fece56 (score90) and 48e00525 as adjacent Main St commercial blocks, 63893fe7 as Dickerman House. Anchor = footprint ring vertex-mean (-72.21021232105262, 44.93578488421053), never the
NRHP point (-72.20981907799995, 44.93595378900005). Identity: reassigned-confident (named footprint; NRHP point in neighbouring commercial block).
Footprint problem: reassigned: NRHP point falls in unnamed neighbour 65fece56 east; chosen named footprint bb82330e includes tower/pavilion plan.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.6m, tower cone to 14.8m from 2.5-story library + corner tower photos; Overture height 11.4m corroborates main roof.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): rear ten tall narrow windows remapped as five symmetrical pairs under the five second-floor bays, tower given a band of three 1/1 windows per floor between granite stringcourse cylinders, east polygonal oriel added, patterned brick band and semicircular (disc) window added above the plaque. Remaining gaps: voussoirs/dated imposts and corbelled eaves still plain bands/blocks; west pavilion still a thin slab.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
