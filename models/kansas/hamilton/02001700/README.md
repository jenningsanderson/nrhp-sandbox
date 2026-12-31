---
nrhp_ref: '02001700'
name: Menno Community Hall
state: kansas
county: hamilton
city: Kendall
address: NE4, NE4, NE4, NE4, S. 15, T. 26S, R. 49W
gers_id: bfc42afb-fe05-407a-8189-06b31f8a208c
overture_version: 2
status: finished
held_reason: null
lon: -101.56442406666667
lat: 37.79427196666666
eave_height_m: 4.7
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001700.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001700.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001700
sculpt: sculpt.py
anchor:
  lon: -101.56442406666667
  lat: 37.79427196666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000458fceaf1c6459c02631adf2a9e5424009ea4aba1c6459c042c81e46ade54240d7af2ab1216459c0ef9bb11eade5424054162aa4216459c08c2a68ffa8e542405b4f6331206459c0afa4260ba9e54240198ee733206459c0f77efed6a9e54240458fceaf1c6459c02631adf2a9e54240
  bbox:
  - -101.5645564
  - 37.7942199
  - -101.5642509
  - 37.7943504
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 80b655de-7ee1-4fe1-b6f0-89ac61886bfc
  judge_agent: 070a3a21-6d33-4451-ae3c-0c96046edb16
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02001700 — Menno Community Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos viewed (SE view). 1937 WPA one-story native limestone hall over cement basement, coursed ashlar, light brown stone with rose streaks, water table at ~4 ft, wood-framed cedar-shingle roof, approx 36x76 ft, small cross-gabled wing projecting south near rear (west). East front: stepped-gabled vestibule, two doors with large paned lights + transoms under projecting gable, high oculus with double arched stone frame/keystones above. North/south: four tall 15-light steel windows evenly spaced with dressed stone lintels/keystones, small 6-light basement windows below water table (4 south, 5 north + shorter 9-light fifth north window). Wing south face two small windows + basement window, east face basement door with fanlight. Chimney rising from center of west wall. Cornerstone tablets NE corner.

## Match decision

Sole candidate, score 27.9 (<34), dist 12.1 m - assumptive nearest<=25 m, identity_held per brief. Convergence is strong: isolated rural site, footprint 26.9x14.4 m with south-west wing notch matching the documented cross-gabled rear wing, main block depth 11.6 m vs stated 36 ft (11.0 m); length oversize vs stated 76 ft (23.2 m) is ML/OSM outline slack. No competing candidate.
Chosen GERS `bfc42afb-fe05-407a-8189-06b31f8a208c` v2, score 27.9, dist 12.1 m,
area 321.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-101.56442406666667, 37.79427196666666), never the NRHP point
(-101.56440614499996, 37.794457211000065).

## Model / stages / palette / heights

Footprint-rooted: main hall u[-11.64,15.23] v[-2.9,8.67] (26.9x11.6 m), wing u[-11.64,-3.6] v[-5.76,-2.9] cross-gabled, u=east/v=north, east gable front. Stage1 gable roof axis u + wing; stage2 east vestibule/double doors/oculus, 4+4 tall windows, basement windows; stage3 water-table band, vestibule stepped gable, west chimney, cornerstone block. Eave 4.7/total 7.4 m photo proportion.

1. Massing: footprint-rooted block/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/signage/steps as documented; lettering not modelled.

Gaps/inference are flagged in held_reason and above; unseen elevations follow the
documented rhythm. Mapillary: checked only where NPS evidence was insufficient
(see Evidence); no Mapillary imagery used in this model.

## Fix round (stage 5)

East entrance doors + transoms moved onto the vestibule's outer east face (u=16.15) so the front entrance reads; steps moved to match. Four south tall windows respaced east of/clear of the south-west wing (none occluded). Oculus reduced/seated fully in the east gable (4.85-5.85 m). Over-length footprint and identity_held flag unchanged.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 02001700 Menno Community Hall (independent judge, did not sculpt)

Evidence viewed: nomination Text extract (Section 7) and Photos contact sheet in
cache-ks1-0 (northwest/east/north exterior views, interior), candidate.gltf
render, README/sculpt.py. Wall colour in the render is the renderer's default
for the textured wall material; materials judged from palette/texture code.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.5/3.0/3.5/4.0/3.0 = 3.40
Verdict: HELD
Largest discrepancy: the two documented east entrance doors are modelled on the main east wall behind the solid vestibule projection box, so the hall's identifying front entrance is invisible
footprintProblem: none

## Critique

- Massing/roof (3.5): one-story gabled hall with cross-gabled south-west wing
  and east gable front matches the photos. But the model follows the footprint
  at 26.9 m long against the documented approx. 36x76 ft (11.0x23.2 m), so it
  is about 16% over-length, and the wing (8.0 m wide) is larger than the
  "small" wing in the photos. Roof pitch and eave height read correctly.
- Openings/bays (3.0): four tall windows + basement lights on north and south,
  the shorter westernmost north window, wing windows and basement door are all
  coded. However the east doors at t=0.42/0.58 fall inside the vestibule box
  (x 15.23..16.15 m, v 0.6..5.2 m) and are occluded; the westernmost south
  window and its basement light (u approx. -8.4 m) are likewise hidden behind
  the wing; and the oculus disc at 5.1-6.25 m sits above the 4.7 m eave on the
  gable, only partly supported by wall. The stepped-gabled vestibule framing
  the entrance is reduced to a plain box with a small gable roof.
- Features (3.5): water-table band at the documented ~4 ft, west-wall chimney
  rising above the ridge as photographed, cornerstone block at the NE corner,
  and entrance steps are present. Cornerstone tablets, dressed lintels/
  keystones and the double-arched oculus frame are not distinguished.
- Materials/color (4.0): light-brown coursed limestone with cedar-shingle roof
  palette matches Section 7 ("light brown with shades of rose").
- Footprint fit (3.0): assumptive match (score 27.9, sole candidate, 12.1 m)
  and identity remains formally held, but convergence is genuinely strong:
  isolated rural site, south-west wing notch matching the cross-gabled rear
  wing, depth 11.6 m vs documented 11.0 m. The over-length outline is the
  footprint's slack, faithfully reproduced. footprintProblem: none (identity
  flag stands in the README; no merged/wrong-building problem found).

## Regression / detail check

Window regularity: tall windows are regular and evenly spaced, basement lights
aligned beneath them — no irregular/overlapping regression; the defects are
occlusion (doors, one south window) not rhythm. Silhouette details checked:
chimney position/height correct, oculus present but floating at the gable,
stepped vestibule gable not actually stepped, no signage/dormers in evidence
or model. No complexity added without evidence.

Fix priority: move the east doors (and transoms) onto the vestibule's outer
east face or recess the vestibule so the doors read, unhide the westernmost
south window, and seat the oculus fully in the gable. That alone should lift
openings above the pass bar; the over-length footprint should stay flagged.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Model follows an over-length footprint (26.9 m vs documented ~23.2 m) and identity remains formally assumptive, though convergence is strong.
footprintProblem: none

Re-judge (independent, did not sculpt/fix): stage-5 render, text/photos cache-ks1-0. East doors/transoms now on vestibule outer face with steps aligned and visible; south tall windows clear of SW wing; oculus seated in gable. Limestone/cedar palette, water table, west chimney, cornerstone retained. Regression/detail: windows regular/aligned with basement lights, no occlusion or overlap, chimney/oculus silhouette evidenced, no invented signage/dormers.
