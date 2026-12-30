---
nrhp_ref: '89001757'
name: US Post Office--Dickinson
state: north-dakota
county: Stark
city: Dickinson
address: 15 E. First St.
gers_id: 0c08039f-e628-42ee-9b48-efbe4f91f4d5
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Round-arch centre
  windows, dentilled cornice/parapet and flat east addition improved; Ohio sandstone trim and name/identity
  trap keep it held.
lon: -102.78431648
lat: 46.88006154
eave_height_m: 9.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001757.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001757.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001757
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Round-arch centre
    windows, dentilled cornice/parapet and flat east addition improved; Ohio sandstone trim and name/identity
    trap keep it held.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -102.78431648
  lat: 46.88006154
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a023a8d02fb259c03bb47ee9a3704740b2ed597c2fb259c0090acdbfa7704740c75c63e135b259c003475dc6a8704740b592b13536b259c0a03138efa4704740a023a8d02fb259c03bb47ee9a3704740
  bbox:
  - -102.7845587
  - 46.8800022
  - -102.7841483
  - 46.8801506
publishable: false
---

# 89001757 — US Post Office--Dickinson

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

US Post Office Dickinson (1917, 1965-66 east addition), 15 E First St. Section 7 + photos viewed: Renaissance/Classical Revival 2-story grey pressed Hebron brick American bond, Ohio sandstone trim, main entrance south/East First facing NP station, 3 first-floor centre windows round-arch transoms/sidelights, dentilled cornice, high brick parapet limestone coping, setback 10ft, 1-story east addition 53ft along First x 80ft deep harmonious brick. Modelled original block + low east addition within footprint.
Match: assumptive: nearest 0.7m score 39.3 but Overture name Lily Pad Apartments (converted historic PO inferred); named Dickinson Post Office 28.8m E rejected as current PO, held.
Chosen GERS `0c08039f-e628-42ee-9b48-efbe4f91f4d5` v2, score 39.3, 0.7m from
NRHP point, 393.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-102.78431648, 46.88006154), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.6m, total 11.0m. Eave 9.6m/parapet 11m 2-story form; Overture height 6.63m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Three round-arch centre windows enlarged with sidelights, entrance below the centre transom; dentilled cornice brackets, high parapet limestone coping, sandstone string course and corner pilasters strengthened; east addition rebuilt as a flat parapeted harmonious block (no shed read); grey Hebron brick explicit; centred on footprint extent. Name/assumptive trap remains as judged. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
