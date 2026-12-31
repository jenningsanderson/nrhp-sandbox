---
nrhp_ref: '83001941'
name: Union National Bank and Annex
state: north-dakota
county: Ward
city: Minot
address: 2 N. Main and 7-11 E. Central Ave.
gers_id: e27ffb6e-c2b7-4007-95d7-c6786319e10b
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Hebron brick/pilasters
  present; deeply recessed Doric entry/entablature/balustrade on far facade barely legible, annex plain.
lon: -101.29254143333333
lat: 48.23672071666667
eave_height_m: 9.5
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001941.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001941.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001941
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Hebron brick/pilasters
    present; deeply recessed Doric entry/entablature/balustrade on far facade barely legible, annex plain.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -101.29254143333333
  lat: 48.23672071666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000000e547c32b55259c031ff32294f1e484020ed7f80b55259c031ff32294f1e4840ecba5c69be5259c0dd00d8254f1e484057fb8568be5259c0810a47904a1e4840422a2048b95259c03f49cb924a1e4840af343a31b55259c069c878944a1e48400e547c32b55259c031ff32294f1e4840
  bbox:
  - -101.2928718
  - 48.2366505
  - -101.2923091
  - 48.2367908
publishable: false
---

# 83001941 — Union National Bank and Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Union National Bank and Annex, 2- and 3-story concrete faced Hebron brick Indiana sandstone, main west facade symmetrical 3 bays center deeply recessed entry large Doric columns crowning entablature sandstone architrave frieze brick/sandstone pilasters balustrade cornice, copper/glass doors sidelights transom clerestory, north/south bays pilasters sandstone caps/bases, south facade 7 bays, annex 3-story east 60ft. Section 7 read; Photos PDF fetched.

Chosen GERS `e27ffb6e-c2b7-4007-95d7-c6786319e10b` v1, score 90.0, dist 0.0m,
area 649.6m2, sources ['OpenStreetMap']. Identity: certain: point-in footprint score 90; bank+annex both in outline.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-101.29254143333333, 48.23672071666667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 10.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Deeply recessed Doric-column entry, entablature/balustrade and Hebron brick/sandstone contrast weak; annex massing plain. Stage-5 fix: Hebron brick via baseColorFactor, deeply recessed dark entry bay behind Doric columns, sandstone entablature and balustrade, sandstone pilasters on main and annex facades and clerestory transom. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
