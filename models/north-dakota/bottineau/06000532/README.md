---
nrhp_ref: '06000532'
name: Main, North Dakota School of Forestry, Old
state: north-dakota
county: Bottineau
city: Bottineau
address: Alexander St. (N of terminus with 2nd St.)
gers_id: 55c3dda5-0998-44c8-9ae0-d218e0847d08
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Red brick, dormers
  and arched windows improved, but four-story south tower/belvedere still does not project as the dominant
  silhouette vs photos.
lon: -100.44013948
lat: 48.83243828
eave_height_m: 9.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000532.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000532.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000532
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Red brick, dormers
    and arched windows improved, but four-story south tower/belvedere still does not project as the dominant
    silhouette vs photos.
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -100.44013948
  lat: 48.83243828
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d31ee516291c59c039b0c167906a4840a78af3812e1c59c0d474875e906a4840362ed27a2e1c59c0c683d2bc886a48409862580f291c59c096ff35c5886a4840d31ee516291c59c039b0c167906a4840
  bbox:
  - -100.4403386
  - 48.8322979
  - -100.4400061
  - 48.8325319
publishable: false
---

# 06000532 — Main, North Dakota School of Forestry, Old

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Old Main (1907-08), Alexander St, Bottineau. Section 7 + Photos 1-3 viewed: lofty 2-story Romanesque Revival brick, 75x76ft, raised basement, 4-story square tower centered/projecting south facade with round-arch entry, 'SCHOOL OF FORESTRY 1907' panel, Palladian 3rd-floor group, open belvedere, pyramidal roof; hipped roof to central platform, pedimented E/W central bays, 4 dormers, 4 chimneys; 1/1 sash, flat lintels 1st floor, round-arch 2nd floor bands, corbelled brick cornice/pilasters, sandstone water table.
Match: certain reassignment: NRHP point ~198m N of campus building; Overture footprint named 'Old Main' and nomination UTM converts onto it; nearest-to-point candidates rejected.
Chosen GERS `55c3dda5-0998-44c8-9ae0-d218e0847d08` v2, score 0.0, 198.0m from
NRHP point, 620.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-100.44013948, 48.83243828), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.5m, total 16.5m. Eave 9.5m/tower top 16.5m from photos + 2-story+attic+4-story tower; Overture height 9.02m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

South tower widened/raised with open columned belvedere, entablature and taller pyramidal roof (total 18.2 m); pedimented projecting E/W central bays and four dormers (2 S + 2 N) added; main hip lowered; red brick and dark glazing made explicit; model centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
