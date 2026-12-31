---
nrhp_ref: '98001341'
name: Roxy Theatre
state: north-dakota
county: Cavalier
city: Langdon
address: 714 Third St.
gers_id: 55134d95-cd96-4aa8-b41c-5801e977c522
status: finished
held_reason: null
lon: -98.36876525000001
lat: 48.759690983333336
eave_height_m: 9.8
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001341
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.36876525000001
  lat: 48.759690983333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c76a4eb99d9758c03414d2753c614840b7c315069b9758c05e937f773c6148408b71fe26949758c04651b17b3c6148401f31d527949758c027bc04a73e6148405d5e6f519c9758c0aa3efca13e61484092cab9b99d9758c0167f25a13e614840c76a4eb99d9758c03414d2753c614840
  bbox:
  - -98.3690018
  - 48.7596576
  - -98.3684175
  - 48.7597245
publishable: true
---

# 98001341 — Roxy Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Roxy Theatre (1936), 714 Third St, Langdon.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (1997): high narrow
Commercial/Streamlined Moderne, site 25ft N-S x 140ft E-W, building-to-land
100%, west side of Third (Main) St, both side walls shared with neighbours;
concrete walls faced brick, asphalt wood roof sloping east to west, two
brick chimneys (north neighbour's, south Roxy's), two metal turrets/vents
from front connected to air exchange, three steel-frame windows above
marquee (centre boarded); bold Streamlined Moderne marquee by Bartl Bros,
curved over-sidewalk canopy repainted red/yellow/white, neon + bulbs,
'ROXY' letters (lettering not modelled, sign board only); entry windowed
swinging doors under marquee, ticket window north side; main floor lobby/
foyer/107ft seating/12ft stage, balcony/projection second floor front.
Match: named 'Roxy Theatre' footprint 315.9m2, 42.9x7.4m = 140x25ft site,
0.7m from point; unnamed point-in duplicate 276m2 rejected for named
full-site outline. Anchor = ring vertex-mean. Frame u east (front +u),
v north; marquee extends east over sidewalk beyond footprint.

Chosen GERS `55134d95-cd96-4aa8-b41c-5801e977c522` v1, score 64.3, 0.7m from
NRHP point, 315.9m2, sources ['OpenStreetMap']. Identity: reassigned: named Roxy Theatre full-site outline 42.9x7.4m chosen over unnamed point-in duplicate 9ba8f33c (276m2) which truncates the 140ft site.
Anchor = footprint ring vertex-mean (-98.36876525000001, 48.759690983333336), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.8m, total 11.2m. Front block parapet 9.8m, auditorium walls 8.6m sloping asphalt roof, vents/chimneys to 10.6m from Section 7 (25x140ft site, 100% coverage) + 1997 photos; no Overture height.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (invented party-wall windows +
blocky marquee): all long side-wall windows deleted, sides blank brick
party walls; marquee rebuilt as stepped curved canopy with front fascia
sign band, stripes and bulb rows, no top slab/sign board; ticket booth
formed under north side; front windows dark steel with centre boarded,
brick chimneys enlarged, turret vents dark metal behind parapet, front
roof darkened to match auditorium. Regression check vs stage-3: complexity
reduced on sides, front rhythm unchanged. Quality verdict/front matter
unchanged — independent re-judge pending.
