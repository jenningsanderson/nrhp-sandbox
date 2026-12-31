---
nrhp_ref: '83001926'
name: Rudolf Hotel
state: north-dakota
county: Barnes
city: Valley City
address: Central Ave. and 2nd St.
gers_id: ccf67a97-fa6d-4dc1-955e-8e00813f01b6
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged/oversize
  rear footprint unchanged; wide dentilled cornice and recessed parapet panels still token in silhouette.
lon: -98.0026729
lat: 46.922603699999996
eave_height_m: 12.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001926.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001926.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001926
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged/oversize
    rear footprint unchanged; wide dentilled cornice and recessed parapet panels still token in silhouette.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -98.0026729
  lat: 46.922603699999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000045c3bd8d288058c0cdb1bcab1e76474059a5f44c2f8058c00812256b1e764740ac472b082f8058c05cf9d115117647409865f448288058c0219969561176474045c3bd8d288058c0cdb1bcab1e764740
  bbox:
  - -98.002887
  - 46.9223964
  - -98.0024588
  - 46.922811
publishable: false
---

# 83001926 — Rudolf Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Rudolf Hotel (1907), Central Ave & 2nd St, Valley City. Section 7 + Photos 1-3: three-story Classical Revival brick, 100ft frontage west on Central + 100ft south on Second, red pressed brick street facades, yellow brick alley elevations, brick corbels/stone ledge between floors, Doric pilasters two stories with stone capitals, wide painted metal cornice/dentils, parapet recessed panels/stone coping, paired upper windows, ground retail/hotel entrance west centre. Footprint 32.6x45.8m (frontages exceed 100ft due merged rear), assumptive nearest 7.3m; u east, front west/south.

Chosen GERS `ccf67a97-fa6d-4dc1-955e-8e00813f01b6` v2, score 32.7, 7.3m from
NRHP point, 1418.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive nearest 7.3m (score 32.7); corner plan/frontages converge.
Anchor = footprint ring vertex-mean (-98.0026729, 46.922603699999996), never the NRHP point.
Status: held — assumptive nearest <=25m (7.3m, score 32.7<34); identity flagged.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.8m, total 13.8m. Eave/cornice 12.8m three stories, parapet 13.8m; Overture height 10.85m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): Doric pilasters with capitals/bases completed on both street facades, wide dentilled cornice with bracket rows and stone banding, ground-floor retail glass and a canopied hotel entrance surround added, and the red street brick vs yellow alley brick split made explicit (pale alley elevations east/north); dark glazing replaces near-white accent. Paired upper-window rhythm kept; merged-rear/assumptive trap unchanged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
