---
nrhp_ref: '86000724'
name: Randolph Tabernacle
state: utah
county: rich
city: Randolph
address: Off UT 16
gers_id: 3648ceee-42ea-4c2c-8c8d-94d69d15a0e6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -111.1855847882353
lat: 41.665104299999996
eave_height_m: 7.0
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000724.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000724.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000724
anchor:
  lon: -111.1855847882353
  lat: 41.665104299999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000120000009b9b25b7dccb5bc04f5c8e5720d54440782403e5dbcb5bc0ba9cb75620d544401805c1e3dbcb5bc012f6ed2422d54440305bfcb7dccb5bc03c759b2622d5444006dc4eb6dccb5bc08eaf3db324d54440fe68931ee1cb5bc035acf3b924d5444093286a1fe1cb5bc0a0aa9dbc23d54440bc033c69e1cb5bc0a0aa9dbc23d54440f715b545e3cb5bc0356a74bd23d544406256de44e3cb5bc009ed8b3a29d54440cbc97a20e8cb5bc09eac623b29d544402ae9bc21e8cb5bc0625d26d41dd54440a4761ac4e2cb5bc038de78d21dd54440d916afc3e2cb5bc01478279f1ed5444058fc4bf7dfcb5bc0eaf8799d1ed544408d9ce0f6dfcb5bc0312f76b11fd544409b9b25b7dccb5bc073f0f1ae1fd544409b9b25b7dccb5bc04f5c8e5720d54440
  bbox:
  - -111.1860432
  - 41.6649726
  - -111.185296
  - 41.6653208
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 3.0
  - 1.0
  footprint_fit: 1.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000724 — Randolph Tabernacle

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Randolph Tabernacle (1898-1914), one-story brick Victorian Eclectic with two-story tower, original c.50x120 ft, 3 bays wide x 4 deep, false buttresses, round-arch opening each bay, polygonal rear bay with tent roof, irregular gable/gablet roofs with fishscale shingles and stickwork, tower at front of southernmost bay with main entrance, bell-cast roof to vented square panel then domed slate-fishscale section, red brick with yellow-brick pilasters/corbelling/bands/arches, windows 3 vertical panes + semicircular transom. Large early-1980s rear addition modelled as low east volume. Photo 1 viewed.

## Match decision

Top candidate 3648ceee score 64.5, dist 0.5 m, name 'Randolph Tabernacle', but 1570 m2 merged complex trace (62x38 m) far larger than 50x120 ft original - tabernacle + rear addition + adjoining volumes. Accepted by name/point, identity held for merged trace; original chapel+tower sculpted in west portion, addition east.
Anchor = footprint ring vertex-mean (-111.1855847882353, 41.665104299999996),
never the NRHP point [-111.18573139699998, 41.66515737800006]. Footprint 1569.8 m2,
dist 0.5 m, score 64.5, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Randolph Tabernacle'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.0 m, total 16.5 m. Eave 7.0 m / total 16.5 m from nomination description + photo proportion; Overture height 4.98467493057251 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Merged-trace slab plinth removed (chapel-only plinth); 1980s addition demoted to a low flat-roofed subordinate volume (segmented flat roof) so the chapel reads first; front tower raised with bell-cast roof, vented panel openings and domed fishscale cap to 17.6 m, stacked round-arch openings and oculus; false buttresses/corbelling/bands recoloured yellow-brick trim against red brick; polygonal rear bay retained. Merged footprint still flagged - re-match/split not done in this round (building dirs only).

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Randolph Tabernacle (86000724)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 1/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 1/5

Final scores: 1/2/2/2/1 = 1.60
Verdict: HELD
Largest discrepancy: The 1,570 m2 merged complex trace dominates: a huge pale low slab/addition overwhelms a shrunken tabernacle whose two-story tower, bell-cast/domed cap, buttressed round-arch bays and polygonal rear bay are barely legible.
footprintProblem: merged

## Fix instructions

Sculpt the original c.50x120 ft chapel at true scale in the west portion and demote/remove the east addition volume so it cannot read as the building; raise the front tower with bell-cast roof, vented panel and domed fishscale cap; add 3x4 bay rhythm with false buttresses and round-arch 3-pane+transom windows, polygonal tent-roof rear bay; red brick with yellow-brick pilasters/bands. Re-match/split the merged footprint if possible.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 2/2/2/3/1 = 2.00
Verdict: HELD
Largest discrepancy: Merged-complex addition still dominates as a huge low flat-roofed slab in the foreground; the chapel tower with bell-cast/domed cap is tiny and buried, and buttressed round-arch bays do not read at true 50x120 ft scale.
footprintProblem: merged
Regression check: Colour/banding improved vs stage-3 and slab plinth removed, but addition massing regression persists; no opening regularity gain visible.
