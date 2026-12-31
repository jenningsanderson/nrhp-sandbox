---
nrhp_ref: '84000336'
name: Orleans County Courthouse and Jail Complex
state: vermont
county: Orleans
city: Newport
address: Main St.
gers_id: a42260e9-7bc6-4a09-aa5f-0fa087087070
status: held
held_reason: "below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Only the courthouse\
  \ is modelled \u2014 the 1903 jail and jailhouse that make this a complex remain absent (explicit partial)\
  \ \u2014 and the tower is still two tall narrow cream stages (arcaded 15.0-20.2 m and clock 20.2-25.4\
  \ m on a c.4 m plan, oversize 1.9 m clock discs, tiny louver arches) on stepped boxes rather than a\
  \ bellcast slate taper, so the 104 ft tower still reads as a chimney stack; clock pediments/consoles,\
  \ butt-shingled tympanum and jerkinhead hood absent."
lon: -72.210744875
lat: 44.934993575
eave_height_m: 8.8
total_height_m: 31.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000336.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000336.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000336
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: "below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Only the courthouse\
    \ is modelled \u2014 the 1903 jail and jailhouse that make this a complex remain absent (explicit\
    \ partial) \u2014 and the tower is still two tall narrow cream stages (arcaded 15.0-20.2 m and clock\
    \ 20.2-25.4 m on a c.4 m plan, oversize 1.9 m clock discs, tiny louver arches) on stepped boxes rather\
    \ than a bellcast slate taper, so the 104 ft tower still reads as a chimney stack; clock pediments/consoles,\
    \ butt-shingled tympanum and jerkinhead hood absent."
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'complex partial: chosen footprint is courthouse + entrance pavilion; 1903 jail and
  jailhouse behind are separate masses not in this footprint and not modelled; rejected 77c46083 merged
  2922m2 ML blob'
sculpt: sculpt.py
anchor:
  lon: -72.210744875
  lat: 44.934993575
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000135a208b7e0d52c0ac3022f6ae774640957d57047f0d52c0711871a6ae7746405b8583737c0d52c0998235cea6774640b0613c39790d52c02df41ceca877464020faa4c97b0d52c0464bd4c1b07746400e8c17667c0d52c058fe7c5bb0774640251301987c0d52c0283229f4b077464060819ebc7e0d52c0be254a8caf774640135a208b7e0d52c0ac3022f6ae774640
  bbox:
  - -72.2108775
  - 44.934778
  - -72.2105239
  - 44.9350877
publishable: false
---

# 84000336 — Orleans County Courthouse and Jail Complex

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

- Courthouse 2-story 3x9-bay brick Queen Anne block 47x90ft, steep slate hip roof, two-stage clock tower rising 104ft from central 2.5-story entrance pavilion.
- Syrian-arch entry recessed in pavilion, stringcourses, arcade of three round-arch windows above, pedimented pavilion gable with butt-shingled tympanum and jerkinhead window hood.
- Tower: bellcast slate base, arcaded first stage with three round-arch windows per elevation, clock stage with pediments, pyramidal roof. Side elevations arcade of four tall windows over four lower. Jail/jailhouse behind separate. Photos front/side and jail.

## Match decision

Chosen a42260e9 name-sim 1.00 area527 (47x90ft courthouse + pavilion); rejected 77c46083 score28 area2921.6 merged downtown blob, bb82330e Goodrich Library, 2484e438 U.S. Courthouse. Anchor = footprint ring vertex-mean (-72.210744875, 44.934993575), never the
NRHP point (-72.21015732799998, 44.93551195900005). Identity: reassigned-named (score 25, name-sim 1.00, 63.2m; merged ML blob rejected).
Footprint problem: complex partial: chosen footprint is courthouse + entrance pavilion; 1903 jail and jailhouse behind are separate masses not in this footprint and not modelled; rejected 77c46083 merged 2922m2 ML blob.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 8.8m, clock tower total 31.7m (documented 104ft); Overture height 17.8m is tower-stage scale, not total.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): block narrowed to documented 47 ft (14.3 m) inside the footprint, tower stages widened (arcaded stage 4.2x3.8 m) with stepped bellcast slate base, three round-arch windows on every arcaded elevation, canted-corner clock stage with clock faces and louvered arches below on every elevation, cornice bands, and small side edge windows. **Partial complex, explicit:** only the courthouse is modelled; the 1903 jail and jailhouse are separate masses outside this footprint and remain unmodelled.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
