---
nrhp_ref: 82000173
name: Wo Hing Society Building
state: hawaii
county: Maui
city: Lahaina
address: 848 Front St.
gers_id: b641f94c-d78a-4b34-8ea0-c70b945405b8
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; DESTROYED/UNCERTAIN: 848 Front St in 2023 Lahaina fire area;
  shallow footprint not verified as historic building'
lon: -156.68017650000002
lat: 20.877572999999998
eave_height_m: 6.6
total_height_m: 9.05
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000173.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000173.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000173
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality
    noted, iteration continues; DESTROYED/UNCERTAIN: 848 Front St in 2023 Lahaina
    fire area; shallow footprint not verified as historic building'
  sculptor_agent: 4d5cc557-f12c-45ad-8e8c-c605b456397b
  judge_agent: 299ffd6b-792f-4772-b83b-1e747b93c15e
  fix_agent: 5ab634d2-e8c3-4ab4-9570-4a9b7abbecad
  rejudge_agent: 26c99013-fc25-406e-92f9-0e94482901b2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -156.68017650000002
  lat: 20.877572999999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000005a475513c49563c0787fbc57ade0344013f4177ac49563c00740dcd5abe034402579aeefc39563c01135d1e7a3e034406ccceb88c39563c08274b169a5e034405a475513c49563c0787fbc57ade03440
  bbox:
  - -156.680234
  - 20.877501
  - -156.680119
  - 20.877645
publishable: false
---

# 82000173 - Wo Hing Society Building

Bespoke `sculpt.py` (no arguments, writes `candidate.gltf`; final = stage 3,
judge later by separate agent). Rounds `rounds/stage-1.gltf`,
`stage-2.gltf`, `stage-3.gltf` (= candidate). Rendered `render.png` via
`pipeline/render_gltf_png.py`, compared with nomination photo. No generator,
no photo textures. Index/county README are coordinator's; not touched.

## Evidence
Section 7 read; Photo p.1 front from west viewed. Details in sculpt.py docstring.

## Match decision
Only nearby candidate b641f94c, 33.3m, narrow 15.1x5.7m; farther candidates rejected as other Front St buildings. DESTROYED/UNCERTAIN after Lahaina 2023 fire: footprint not verified as historic building, may be remnant/replacement; historic form compressed into it.

## Stages
1 compressed block+verandah+hip; 2 posts/rails/3-bay openings/returns; 3 dormer/sign panels/bands.

## Gaps / held flags
DESTROYED/UNCERTAIN 2023 fire; depth compressed; gate/fence not modelled. Eave 6.6 m, total 9.2 m.

## Stage 5 fix round (judge HELD 2.70)
Hip roof replaced with gable roof per Section 7 (ridge 8.9 m, total
9.05 m at dormer); central dormer/gablet rebuilt manually breaking the
front slope with three pale windows; red windows removed (sign panels/
band only, narrowed); lower verandah returns added for 3-sided
verandah. Fire/footprint held flag and GERS unchanged — footprint fit
still unverified. `rounds/stage-5.gltf` saved, render re-checked.
FOOTPRINTS unchanged.

## Judge reviews

# JUDGE — 82000173 Wo Hing Society Building

Independent judge (did not sculpt these models). Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3 (SKILL.md judge loop). Categories: massing/roof, openings/bays, features, materials/color, footprint fit.

Final scores: 2.5/3.0/3.0/3.0/2.0 = 2.70
Verdict: HELD
Largest discrepancy: Footprint/match itself: 15.1x5.7 m outline 33.3 m away is far too shallow for the historic two-story building with 3-sided verandahs, and after the 2023 Lahaina fire it is unverified as historic fabric — historic form is compressed into a possibly remnant/replacement outline; model also uses a hip roof where Section 7 says gable.

Independent judge (did not sculpt). Evidence: Section 7 (two-story wooden society building c.1909, 848 Front St, 3-sided verandah both floors, gable roof corrugated iron) and Photo p.1 front from west (symmetrical 3-bay front, central double doors both floors, flanking windows and vertical sign panels, patterned balustrade, central dormer/gablet with three windows, gate/fence). Render compared.
- Massing/roof 2.5: two-story verandah block and dormer intent present, but hip roof contradicts gable text/photo, dormer is buried/broken in hip slope, and depth compression makes proportions unrecognisable from side.
- Openings/bays 3.0: symmetrical central doors + flanking windows both floors is correct rhythm; verandah returns only partial (upper rails), lower 3-sided verandah not shown.
- Features 3.0: sign panels/band and dormer windows attempted; patterned balustrade generic, gate/fence absent (noted, outside footprint).
- Materials/color 3.0: pale walls, grey corrugated roof and red sign accent are plausible vs B&W photo; red window units overstate colour.
- Footprint fit 2.0: only nearby candidate b641f94c at 33.3 m, narrow 15.1x5.7 m; farther candidates rejected as other Front St buildings. DESTROYED/UNCERTAIN 2023 Lahaina fire status means this cannot be scored as a verified match; shipping as held with that flag is honest, passing it is not.
Regression/detail: dormer/sign additions do not cure roof-form or footprint defects; no window irregularity regression.

## Re-judge (independent, stage-5 fix)
Re-judge scores: 3.0/3.0/3.0/3.5/2.0 = 2.90
Verdict: HELD
Largest discrepancy: Hip replaced by gable per Section 7, central dormer with three pale windows rebuilt, red confined to narrowed sign panels/band, lower verandah returns added — but footprint/match remains dispositive: 15.1x5.7 m outline 33.3 m away, depth-compressed for a 3-sided-verandah two-story building and unverified as historic fabric after 2023 Lahaina fire; dormer still small/buried in an overly steep gable slope vs low corrugated roof in Photo p.1, patterned balustrade generic, gate/fence absent.
Regression check: No regression — roof form corrected, red windows removed, symmetrical 3-bay rhythm retained. Footprint unchanged 2.0. Mean <3.5 and footprint <3, hence HELD.
