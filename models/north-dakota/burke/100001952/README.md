---
nrhp_ref: '100001952'
name: Burke County World War Memorial Hall
state: north-dakota
county: Burke
city: Flaxton
address: 101 1st St.
gers_id: e67d877c-3a69-434f-9442-bddada7ca73b
status: finished
held_reason: null
lon: -102.392789025
lat: 48.899556175
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001952.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001952.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001952
  photos_digitized: false
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.392789025
  lat: 48.899556175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f20a9cf1f9959c0990f087426734840c5e57805229959c097d5856929734840ecdcb419279959c065daa3dc227348407cb779e3249959c0d2544fe61f7348401f20a9cf1f9959c0990f087426734840
  bbox:
  - -102.3930115
  - 48.899411
  - -102.3925666
  - 48.8997013
publishable: true
---

# 100001952 — Burke County World War Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized (Photos PDF not digitized; Text PDF figures used).

## Evidence + match decision

Burke County World War Memorial Hall (1931 Art Deco), 101 1st St, Flaxton.
Section 7 viewed (Photos PDF not digitized): two-story brick 50x100ft, entrance
SW on First St up five concrete steps between concrete walls, double doors,
limestone architrave inscription (lettering not modelled), 4ft vertical brick
pilasters corners/centre with limestone geometric detail, cloistered entry
pilasters, pair 6/6 windows each level either side of entry with brick triangles
above, three narrow 4-lite centre windows, stepped brick parapet, flat tar roof;
NW Davis Ave side five bays pilasters, paired/triple windows, overhead door NE
bay; NE rear projected entry shed roof; SW side boarded windows, 1-story
concrete-block bathroom addition first bay; stucco concrete foundation windows.

Chosen GERS `e67d877c-3a69-434f-9442-bddada7ca73b` v4, score 90.0, 0.0m from
NRHP point, 448.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, plan 31.7x14.0m in frame vs nomination 50x100ft, SW front on First St.
Anchor = footprint ring vertex-mean (-102.392789025, 48.899556175), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 9.4m. Two-story hall+basement parapet 8.6m, stepped centre 9.4m; interior ceiling 19ft. Frame u NE long axis, front -u (SW). Photos not digitized; Text-PDF figures viewed.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
