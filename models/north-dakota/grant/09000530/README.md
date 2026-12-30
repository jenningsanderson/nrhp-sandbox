---
nrhp_ref: 09000530
name: Evangelisch Lutheraner Dreieinigkeit Gemeinde
state: north-dakota
county: Grant
city: New Leipzig
address: 63rd St., SW section 15 Township 135 Range 90
gers_id: d35c9cc8-49cf-4e4d-aa55-00f605945dad
status: finished
held_reason: null
lon: -101.9666714625
lat: 46.5011977125
eave_height_m: 4.6
total_height_m: 14.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000530.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000530.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000530
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 4
  - 3
sculpt: sculpt.py
anchor:
  lon: -101.9666714625
  lat: 46.5011977125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000cf1bddf7de7d59c0e1794e1f264047408e8b0f58de7d59c0e1794e1f26404740f9cb3857de7d59c0f374ae2825404740dc59057bdd7d59c08834852925404740a6b9707bdd7d59c07539252026404740e8d9acfadc7d59c00af9fb2026404740a71831fddc7d59c07940d9942b4047408e5a61fade7d59c0ba0155922b404740cf1bddf7de7d59c0e1794e1f26404740
  bbox:
  - -101.9667345
  - 46.501134
  - -101.9666125
  - 46.50133
publishable: true
---

# 09000530 — Evangelisch Lutheraner Dreieinigkeit Gemeinde

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Evangelisch Lutheraner Dreieinigkeit Gemeinde (Trinity Lutheran, 1902-05,
tower 1909, apse 1942), 63rd St SW, New Leipzig vicinity.
Evidence read: Section 7 (Photos PDF NOT digitized - placeholder; photo
captions in Text PDF): Gothic Revival wood frame, main section approx
23x42ft, concrete foundation, gable roof asphalt shingles, horizontal lap /
white vinyl siding (1997), three Gothic arch windows east + west; bell tower
+ steeple over new south entrance approx 10x13ft, two-light Gothic fixed pane
over four-pane wood doors, three concrete steps, rectangular window each side
of entrance, skirt roof wood shingles with small gable for light, tower
rectangular with single round light south, bells above main gable peak in
louvered openings, finials removed, eight-sided wood-shingle steeple, wooden
cross at pinnacle + small cross north gable peak; 1942 five-sided apse rear,
roof connects 3ft below ridge same pitch, Gothic windows NW/NE walls, small
hip-roofed side rooms extending 2ft beyond nave width, brick chimney east
room junction. Fence/gate/sign/cemetery not modelled.
MATCH FLAG (held): NRHP point 211m north of the only candidate, named
'Trinity Church' in Overture, 185.6m2, outline 9.3m wide x 21.6m with south
tower projection - identity by name + isolation + form; point rejected as
erroneous, footprint reassigned. Anchor = ring vertex-mean.
Frame u east, v north; entrance south (-v), apse north (+v).

Chosen GERS `d35c9cc8-49cf-4e4d-aa55-00f605945dad` v1, score 0.0, 211.0m from
NRHP point, 185.6m2, sources ['OpenStreetMap']. Identity: reassigned: NRHP point rejected (211m off); only candidate, Overture name Trinity Church, outline shows nave+tower projection.
Anchor = footprint ring vertex-mean (-101.9666714625, 46.5011977125), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 14.8m. Nave eave 4.6m/ridge 7.6m, bell tower + eight-sided steeple + cross to 14.8m from Section 7 dims (nave 23x42ft, entrance 10x13ft) + photo captions; Photos PDF not digitized, text-only evidence. No Overture height.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (side rooms obscuring third nave
windows + squat steeple/apse overshoot): side rooms shifted north
(v 8.8–11.6) so all three Gothic nave windows clear them; apse roof
rebuilt as clipped hip with five-sided breaks; steeple narrowed/raised
(radius 1.55 m, to 14.3 m, wood-shingle accent distinct from nave roof),
belfry narrowed with dark louvered openings + slats; chimney reduced to
brick scale at east junction; skirt/small-gable junction tidied.
Reassignment identity (211 m) unchanged and still held; text-only evidence.
Regression check vs stage-3: opening counts unchanged. Quality
verdict/front matter unchanged — independent re-judge pending.
