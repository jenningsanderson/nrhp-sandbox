---
nrhp_ref: '66000796'
name: Robbins and Lawrence Armory and Machine Shop
state: vermont
county: Windsor
city: Windsor
address: S. Main St.
gers_id: 02a922bb-760e-4137-904c-09fe01e89848
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix verified:
  open hexagonal cupola on columns with cone cap, west tower loading doors each floor, office wing tied
  in by connector, ridge lowered; brick sash rhythm reads. Still held: roof still steep/oversized, eyebrow
  dormers read as red boxes, footprint merges armory+office+tower.'
lon: -72.38954638
lat: 43.47475655
eave_height_m: 10.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/66000796.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/66000796.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/66000796
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Stage-5 fix verified:
    open hexagonal cupola on columns with cone cap, west tower loading doors each floor, office wing tied
    in by connector, ridge lowered; brick sash rhythm reads. Still held: roof still steep/oversized, eyebrow
    dormers read as red boxes, footprint merges armory+office+tower.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 2.5
footprint_problem: footprint merges armory+office wing+tower; modelled as sub-blocks
sculpt: sculpt.py
anchor:
  lon: -72.38954638
  lat: 43.47475655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000591a053eb1852c03b6d8d08c6bc45400e2a1664f01852c0fd84b35bcbbc4540e345706df21852c029ce5147c7bc45409078c3c7f11852c03b25d698c6bc454007509d58f11852c04d762277c7bc45409f6637e9ec1852c067ca98ccc2bc4540a4ada5dbed1852c0c77ce5e6c0bc45409f97e546ec1852c06f51c13cbfbc4540b2c3f3adea1852c0deb87b6fc2bc4540feb62748ec1852c0b361a81ec4bc45400591a053eb1852c03b6d8d08c6bc4540
  bbox:
  - -72.3897966
  - 43.4745861
  - -72.3893237
  - 43.474956
publishable: false
---

# 66000796 — Robbins and Lawrence Armory and Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 3.5-story brick armory c.100x45ft rectangular, pitched slate roof, eyebrow dormers, open hexagonal wooden cupola (Section 7).
- Square brick tower at west corner with loading doors each floor; 12/12 sash with stone lintels throughout.
- Two-story brick office wing c.35x40ft gabled roof at southern corner. Photos viewed.

## Match decision

confident (named American Precision Museum, point-in-footprint+polygon, score 120). Chosen 02a922bb-760e-4137-904c-09fe01e89848 score 120.0, dist 0.0m,
area 559.7m2, Overture height 19.6, name 'American Precision Museum',
evidence ['point-in-footprint', 'dist 0.0m', 'polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.38954638, 43.47475655), never the NRHP point [-72.389636755574, 43.474919598253].
Footprint problem: footprint merges armory+office wing+tower; modelled as sub-blocks.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 10.6m/ridge 14.6m, cupola 18.8m; Overture height 19.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3, openings_bays 3, features 2, materials_color 3.5, footprint_fit 2.5).
Largest discrepancy: Brick armory, sash rhythm, eyebrow dormers and office wing read (photo 3), but open hexagonal cupola is a solid red drum with cone cap, square west tower with loading doors absent/indistinct, office wing appears detached, roof too steep.

Stage-5 changes, addressing that discrepancy first: cupola rebuilt open hexagonal on columns with rings and cone cap; west tower loading doors each floor with lintels and crown band; office wing tied in with a connector bay; main roof ridge lowered. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
