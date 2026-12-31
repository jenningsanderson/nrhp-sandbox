---
nrhp_ref: '85002985'
name: Kidder County Courthouse
state: north-dakota
county: Kidder
city: Steele
address: Broadway Ave.
gers_id: cc74cdd0-a4ac-4bfd-893c-97dac9107514
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Red brick and paired
  segmental windows now read, but the hipped roof still dominates as a broad flat cap and the projecting
  three-story tower/brackets are weak vs the NE photo.
lon: -99.91484583636363
lat: 46.85484731818181
eave_height_m: 9.6
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002985.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002985.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002985
  photos_digitized: true
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Red brick and
    paired segmental windows now read, but the hipped roof still dominates as a broad flat cap and the
    projecting three-story tower/brackets are weak vs the NE photo.
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.91484583636363
  lat: 46.85484731818181
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000113d844c8dfa58c083177d05696d474041c758b78bfa58c083177d05696d474041c758b78bfa58c0236530eb6a6d47407767edb68bfa58c04cf84ac56b6d47407767edb68bfa58c0ce8eaf986c6d47400cb4965d8bfa58c0ce8eaf986c6d474042542b5d8bfa58c0f62fffd76f6d47401034b09f8ffa58c08befd5d86f6d4740a5f386a08ffa58c09ac9dc216a6d4740f984ecbc8dfa58c0050a06216a6d474047dd184c8dfa58c0050a06216a6d4740113d844c8dfa58c083177d05696d4740
  bbox:
  - -99.9150163
  - 46.8547675
  - -99.9147561
  - 46.8549758
publishable: false
---

# 85002985 — Kidder County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Kidder County Courthouse (1883, ex-hotel), Broadway Ave, Steele. Section 7 +
Photo (from NE, 1984) viewed: two-story brick Italianate, projecting three-story
tower, non-rectangular plan, double brackets, segmentally arched paired
double-hung windows (glass block since 1963, two bricked), mansardic roof
replaced 1913 by multiple hipped roof with two dormers, entrance shifted to
Broadway (south) side, small attached vault west, 1981 brick addition east via
30ft corridor (not modelled), brick piers/corbelling at cornice, front door
transom+sidelights.

Chosen GERS `cc74cdd0-a4ac-4bfd-893c-97dac9107514` v1, score 31.9, 33.1m from
NRHP point, 398.3m2, sources ['OpenStreetMap']. Identity: certain by name+form: named Kidder County Courthouse footprint 19.8x23.0m N of Broadway; nearer thin commercial footprints S/W rejected, 949m2 E block read as 1981 addition/corridor, not modelled.
Anchor = footprint ring vertex-mean (-99.91484583636363, 46.85484731818181), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.6m, total 13.4m. Two stories eave 9.6m, three-story tower 13.4m from 1984 photo; plan 19.8x19.3m + S tower projection.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 (judge HELD fix, 2026-12-30)

red-brick colour + wall factor, lowered hip roof, taller projecting tower with corner piers/corbelling, true paired segmental-arch windows (2 bricked E), brackets all sides, larger dormers.

`rounds/stage-5.gltf` saved; clean `sculpt.py` (no stage argument) builds it as
`candidate.gltf` (hash-identical, verified rc=0 via `~/.local/bin/uv run`).
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos/text; window regularity and silhouette details regression-checked.
Awaiting independent re-judge; HELD scores in `JUDGE.md` unchanged.
