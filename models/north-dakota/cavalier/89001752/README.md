---
nrhp_ref: '89001752'
name: US Post Office--Langdon
state: north-dakota
county: Cavalier
city: Langdon
address: 323 Eighth Ave.
gers_id: 5aab8ef7-7084-431c-893f-44b3875214ba
status: finished
held_reason: null
lon: -98.36944765
lat: 48.7614151
eave_height_m: 4.6
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001752
quality:
  verdict: PASS
  score: 4.0
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 3.5
  - 3.5
  - 4.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.36944765
  lat: 48.7614151
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cae42f88a39758c0931d1b817861484022c50089a69758c0699e6d7f78614840f8455387a69758c0a7107e9873614840a0658286a39758c0d18f2b9a73614840cae42f88a39758c0931d1b8178614840
  bbox:
  - -98.3695395
  - 48.7613402
  - -98.3693558
  - 48.76149
publishable: true
---

# 89001752 — US Post Office--Langdon

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

US Post Office-Langdon (1937-39), 323 Eighth Ave, NE corner Fourth St.
Evidence read/viewed: Section 7 + Photos PDF pp.1-4 (1989 front/rear):
Starved Classicism, fireproof concrete/hollow tile/steel, red matte face
brick American bond, wood window trim, limestone lintels/sills/parapet
coping, concrete front steps, composition flat roof, skylight filled 1980s,
small metal utility building rear (not modelled), set back from Eighth Ave
(facing south) and Fourth St (west), driveway east side to rear parking,
mailing vestibule/loading platform rear north ell. Photos: five-bay south
front, centre entry with surround + steps/rail, tall multi-pane windows with
light lintels, four windows west side, rear windows + loading canopy east
rear, tall brick chimney NE. Match: nearest footprint 8.6m, score 31.4,
224.0m2; larger eastern neighbour across driveway rejected (driveway east
per text). Anchor = ring vertex-mean. Frame u east, v north; front south.

Chosen GERS `5aab8ef7-7084-431c-893f-44b3875214ba` v2, score 31.4, 8.6m from
NRHP point, 224.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: nearest footprint at NE corner 4th/8th facing south; eastern neighbour da36200d rejected across east driveway described in text.
Anchor = footprint ring vertex-mean (-98.36944765, 48.7614151), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 6.8m. Single-story Starved Classicism: parapet 4.6-5.0m, rear chimney 6.8m from 1989 photos; Overture height 3.37m is a mean. Footprint 13.5x16.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
