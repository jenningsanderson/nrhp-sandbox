---
nrhp_ref: '05000625'
name: St. Paul's Lutheran Church
state: north-dakota
county: Mercer
city: Hazen
address: 4474 1st NW
gers_id: b2a1f5b4-8aa2-417b-a7c9-ee1266d6e24e
status: finished
held_reason: null
lon: -101.49853519999999
lat: 47.4293774
eave_height_m: 4.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000625
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3
  - 3.5
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -101.49853519999999
  lat: 47.4293774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bea25bafe95f59c07dea58a5f4b64740a8fc6b79e55f59c07dea58a5f4b64740a8fc6b79e55f59c08dedb5a0f7b64740bea25bafe95f59c08dedb5a0f7b64740bea25bafe95f59c07dea58a5f4b64740
  bbox:
  - -101.498638
  - 47.429341
  - -101.498381
  - 47.429432
publishable: true
---

# 05000625 — St. Paul's Lutheran Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

St Paul's Lutheran Church (1917), Hazen vicinity. Section 7 + Photos 1-2 viewed: rectangular wood church 40x28ft, 12ft ceilings, entrance east up concrete stairs to double doors, 2 windows flanking front door, 4 windows north, 4 + vestry door south, apsidal bay west behind altar, 1/1 sash with fixed half-circle above each, narrow eaves gable returns, single-story steeple atop ridge east end, pyramidal roof + white cross, 4 louvered arches, vinyl siding mimicking wood, asphalt shingles, concrete foundation partial basement.
Match: certain reassignment: nomination UTM 14/311588/5255906 converts onto this footprint 212m S of census point; 40x28ft church within oversize ML outline.
Chosen GERS `b2a1f5b4-8aa2-417b-a7c9-ee1266d6e24e` v4, score 0.0, 212.2m from
NRHP point, 196.2m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-101.49853519999999, 47.4293774), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 11.5m. Eave 4.8m/steeple cross 11.5m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
