---
nrhp_ref: 05000659
name: Dagen's Grocery
state: north-dakota
county: La Moure
city: Jud
address: 616 Central Ave.
gers_id: 053ea9c3-7bce-415c-a9b2-95a4a4ff2264
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Unverified identity/footprint
  (assumptive match, cream station outside footprint); secondarily siding-striped texture and solid-dark
  cream station/billboard.
lon: -98.89751395
lat: 46.527427849999995
eave_height_m: 7.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000659.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000659.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000659
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Unverified identity/footprint
    (assumptive match, cream station outside footprint); secondarily siding-striped texture and solid-dark
    cream station/billboard.
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3
  - 2
sculpt: sculpt.py
anchor:
  lon: -98.89751395
  lat: 46.527427849999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005669e6246fb958c0b1112d1e834347402683ed7170b958c086167e1585434740bf10cd9772b958c034aec96482434740f0f6c54a71b958c05fa9786d804347405669e6246fb958c0b1112d1e83434740
  bbox:
  - -98.8976192
  - 46.5273568
  - -98.8974087
  - 46.5274989
publishable: false
---

# 05000659 — Dagen's Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Dagen's Grocery (1905 store/hotel + 1920s cream station), 616 Central Ave, Jud.
Evidence read/viewed: Section 7 + Photos PDF pp.1-6 (2005): two conjoined
wood-framed buildings, rectangular two-story store/hotel, pressed tin siding,
flat tar roof behind foot-high parapet, metal cornice on doubled scroll
brackets at corners + centre north; north facade hotel lobby entry east end
flanked by two 1/1 windows, west storefront wooden bulkhead + two 6/6 display
windows separated by asphalt-shingled shed-roof entry addition jutting 5-6ft,
door in its west wall; six 1/1 second-story windows north (eastern two +
ground one boarded 1952); west facade two upper windows + Coca-Cola billboard
first floor + cream station door centre, boarded display window, 'Cream
Station' sign; cream station single-story south side, metal gable roof,
faux-brick asphalt, boomtown facade; south facade entry shed centre with
wood stair to roof + second-story door, SE half three upper + two ground 1/1;
east wall one ground + one upper window. Barn south NOT modelled (separate).
MATCH FLAG (held): nearest plausible footprint 30.9m NE, score 9.1, 122.6m2,
13.5x9.0m on Jud's 42-degree grid; grain bins north rejected as too small.
Identity assumptive. Anchor = ring vertex-mean. Frame u NE along front,
v NW; front (north facade) at +v, cream station at -v (south).

Chosen GERS `053ea9c3-7bce-415c-a9b2-95a4a4ff2264` v1, score 9.1, 30.9m from
NRHP point, 122.6m2, sources ['OpenStreetMap']. Identity: assumptive: nearest plausible 13.5x9.0m block on Jud 42deg grid; smaller grain-bin circles rejected.
Anchor = footprint ring vertex-mean (-98.89751395, 46.527427849999995), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.4m, total 7.8m. Two 12ft ceilings + parapet: eave/parapet 7.4-7.8m from Section 7 interior heights + 2005 photos; no Overture height. Footprint 13.5x9.0m main block; cream station modelled attached south per text/photos, extending beyond footprint.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Identity remains assumptive (30.9 m, score 9.1) — not verifiable from match
evidence alone; cream-station extension beyond the chosen footprint is
explicit above and in the sculpt docstring, identity/footprint held flag
unchanged. Sculpt fixes: ashlar replaced with light pressed-tin pattern
(main block) vs dark faux-brick asphalt (cream station + entry shed), dark
glass (accent no longer red-brown), both eastern upper + eastern ground
north windows boarded, boomtown facade raised above the pale metal gable
roof with Cream Station sign board above the west door, billboard framed.
Regression check vs stage-3: opening counts unchanged. Quality
verdict/front matter unchanged — independent re-judge pending.
