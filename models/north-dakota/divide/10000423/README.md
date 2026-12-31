---
nrhp_ref: '10000423'
name: Travelers Hotel
state: north-dakota
county: Divide
city: Noonan
address: 121 Main St
gers_id: c45575e2-a2ca-4e5e-bc84-3c07c20a9100
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Grey pressed-sandstone,
  segmental windows and stepped cornice improved, but merged/assumptive 755 m2 footprint vs 2500 sq ft/floor
  hotel fails fit.
lon: -103.00868465833332
lat: 48.890273075
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000423.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000423.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000423
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Grey pressed-sandstone,
    segmental windows and stepped cornice improved, but merged/assumptive 755 m2 footprint vs 2500 sq
    ft/floor hotel fails fit.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.00868465833332
  lat: 48.890273075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000ee0d19ea8bc059c0b18119f8f6714840290fc1278cc059c00a37740ef971484073918ce692c059c040225cb7f77148401a1b159392c059c0180b43e4f471484050d54ede91c059c0aadd0abcee7148400bdc700e8dc059c06e63fdb0ef7148407c7dad4b8dc059c05bd82ec8f1714840d69a9c908cc059c0efc517edf17148408e3056e58cc059c0fa9573cef47148405e1c4b0e8ec059c04733bb93f47148401ca0ea468ec059c0f9bd4d7ff6714840ee0d19ea8bc059c0b18119f8f6714840
  bbox:
  - -103.0089661
  - 48.8900981
  - -103.0085397
  - 48.8904131
publishable: false
---

# 10000423 — Travelers Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Travelers Hotel (1909), 121 Main St, Noonan. Section 7 read (Photos not digitized): 2-story rectangular brick hotel, 5000sqft total, grey pressed sandstone brick exterior over red brick, poured concrete foundation, segmented-arch windows, stepped cornice across front, shed roof sloping front-to-back hidden by built-up brick front/side parapet walls, 2 large picture windows originally front (now smaller), lobby entry with sidelights, 12 rooms upstairs double-hung windows. Lots 50x140ft facing Main St (east).
Match: assumptive+merged: nearest footprint 8.7m, score 31.3 (<34), 755m2 merged block vs 2500sqft/floor hotel; hotel block modelled within footprint, identity held.
Chosen GERS `c45575e2-a2ca-4e5e-bc84-3c07c20a9100` v4, score 31.3, 8.7m from
NRHP point, 755.1m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-103.00868465833332, 48.890273075), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.6m, total 8.8m. Eave 7.6m/parapet 8.8m from 2-story form; Overture height 4.04m is merged-block mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Grey pressed-sandstone brick made explicit (was rendering tan); segmental-arch upstairs windows, picture windows with lobby sidelights, pronounced stepped cornice and concrete foundation clarified. Merged/assumptive footprint trap remains as judged — hotel block stays at documented 2,500 sq ft/floor within the oversize outline. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
