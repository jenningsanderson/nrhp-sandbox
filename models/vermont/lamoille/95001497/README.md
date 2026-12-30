---
nrhp_ref: '95001497'
name: Lamoille County Courthouse
state: vermont
county: Lamoille
city: Hyde Park
address: Main St.
gers_id: 56823779-bf9f-4b58-bcd8-f32ca32d38c1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Elongated 757 m2
  footprint still resolved by an invented low rear residual wing (12x6.5 m) not in Section 7/photo; the
  courthouse proper is now well modelled, but footprint fit to the real 5x6-bay building remains below
  the pass bar.
footprint_problem: oversize/elongated footprint (757m2, ~33m deep) vs documented 5x6-bay main block; stage
  5 reduces the footprint-driven rear annex to a low 1-story residual wing (form still inference), main
  block+NE tower at front (NE) end
lon: -72.6174849
lat: 44.5929997125
eave_height_m: 10.5
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001497.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001497.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001497
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 2.5
  sculptor_agent: d8f7649a-4013-4588-ab68-ec61acbb9cee
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Elongated 757
    m2 footprint still resolved by an invented low rear residual wing (12x6.5 m) not in Section 7/photo;
    the courthouse proper is now well modelled, but footprint fit to the real 5x6-bay building remains
    below the pass bar.
sculpt: sculpt.py
anchor:
  lon: -72.6174849
  lat: 44.5929997125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f3d2a81b832752c062a1d634ef4b464074603942862752c0efa2f9ade74b46406798da52872752c0e8b17790e84b464013211a82882752c043ef4394e54b46400394861a852752c039c3c36ae24b464051bea085842752c0bb1171cee34b4640f2fd1e06842752c0bb873a62e34b46400c4ff921802752c022a413aeec4b4640f3d2a81b832752c062a1d634ef4b4640
  bbox:
  - -72.6177068
  - 44.5928472
  - -72.6171956
  - 44.5932375
publishable: false
---

# 95001497 — Lamoille County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` (`stage-5-render.png`) and regression-checked
against stage 3. **Stage-3 judge scores below; no stage-5 score claimed —
awaiting independent re-judge.**

## Evidence (nomination Text Section 7 read; Photos viewed; cache-lamoille)

- 1911-12, 2.5-story 5x6-bay dark-red common-bond brick, hipped slate roof, large modillion cornice, faces north/NE to Main St (Sec.7, photo 1 viewed)
- 3.5-story hip-roofed clock tower offset at NE corner of front facade, clock faces under hipped dormers, paired round-arch louvers, 11ft weathervane; NW corner similar massing only 2 stories
- 1-story 3-bay front portico, four Tuscan columns on pedestals, union-jack balustrade repeated on porch roof deck; paired 1/1 windows, round-arch second-story with radiating transoms, splayed lintels
- Six hipped dormers (front wall dormer with terra-cotta panel, sides louvered, three rear); sandstone water table

## Match decision

Chosen 56823779 score64.5 dist0.5m name-sim 1.00; 3d79d517 Sheriff Dept (6.7m) and 35ab22c9 (19.8m) rejected as separate buildings. Rotated plan: front short facade NE, tower at its east end. Anchor = footprint ring vertex-mean (-72.6174849, 44.5929997125), never the
NRHP point (-72.61741304699996, 44.59320430400004). Footprint problem: oversize/elongated footprint (757m2, ~33m deep) vs documented 5x6-bay main block; rear portion treated as lower annex, main block+NE tower modelled at front (NE) end.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.5m, main ridge 13.8m, tower roof 17.5m + weathervane to 19.5m from 2.5/3.5 stories+photo; Overture height 9.05m near eave.
Gaps/inference: Rear residual wing form inferred from elongated footprint only (reduced stage 5); clock faces plain discs, terra-cotta lettering plain panel, union-jack balustrade simplified to rails.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.20/5** (massing_roof 3.0,
openings_bays 3.5, features 3.5, materials_color 3.5, footprint_fit 2.5).
Largest discrepancy: elongated footprint resolved by inventing a large
lower rear annex not in Sec.7/photo, while the documented tower was
modelled only above the eave (no tower massing through the front facade,
NW 2-story corner absent) and only 3 of 6 dormers were present.

Stage-5 changes: NE clock tower carried full height to the ground,
projecting 0.2 m proud of the front/east walls, with paired windows
through both main floors, paired round-arch louvers, clock discs under
the pyramid eave and a tower cornice; NW corner given its documented
similar-but-2-story massing (projecting, own hip roof + cornice, paired
windows front/west). All six hipped dormers now present (front wall
dormer, one louvered side dormer each side, three rear). Invented annex
reduced from 15x9.5 m / 7 m + hip to a low 1-story residual wing
(12x6.5 m, 4.2 m + shallow hip, few plain openings), still labelled
footprint-driven inference. Front/side windows split into the documented
paired 1/1 units; basement lights added on the water table.

Regression/detail pass vs stage 3: main block, hip roof, portico, front
5-bay rhythm (outer bays moved onto the projecting NW/tower faces, inner
bays unchanged), side bay rhythm (corner bays now on tower/NW faces),
palette and weathervane unchanged; paired windows regular, no
overlapping/irregular openings, no new unevidenced feature. Rendered
(`stage-5-render.png`) and compared with stage 3/photo 1: tower reads
through the facade to the ground, NW corner present, rear dormers and
reduced rear wing visible. `candidate.gltf` verified identical to
`rounds/stage-5.gltf`. **Verdict pending independent re-judge; status
unchanged (held), no new score claimed.**
