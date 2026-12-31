---
nrhp_ref: '14000588'
name: U.S. Inspection Station--St. John, North Dakota
state: north-dakota
county: Rolette
city: St. John
address: ND 30
gers_id: 906913ef-1745-487f-a744-49516e01ecf7
status: finished
held_reason: null
lon: -99.65858851666667
lat: 48.99871983333333
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000588
quality:
  verdict: PASS
  score: 3.9
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 75f6c361-7ce7-446f-bfd8-cbd82f137011
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 4
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -99.65858851666667
  lat: 48.99871983333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001ee626c522ea58c0d0d38041d27f48407c41b04f25ea58c06f1bfcb3d57f48404c5bb79c26ea58c01b457b61d77f4840b5d7272529ea58c0729879bcda7f4840a90fc9352aea58c0af88505bd97f4840dc7d33d623ea58c00cc457e0d07f48401ee626c522ea58c0d0d38041d27f4840
  bbox:
  - -99.6588263
  - 48.9985619
  - -99.6583722
  - 48.9988628
publishable: true
---

# 14000588 — U.S. Inspection Station--St. John, North Dakota

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

U.S. Inspection Station-St. John (1931), ND 30 at Canadian border.
Evidence read: Section 7 (Photos PDF NOT digitized - placeholder):
rectangular 1.5-story side-gabled wood frame, English bond brick veneer,
faces northeast onto curving ND 30; two 1-story hipped-roof 4-bay garage
wings either side, painted metal clapboard; wood shingle roofs; 1/1 metal
double-hung windows first level; centred front brick kiosk addition across
three middle bays, 4 window bays front, storefront aluminium door + sidelight
+ transom at side facing south/southeast; exposed end front bays jack arch +
concrete keystone/sills, commemorative plaque; ogee cornice; flat-roofed
two-lane porte-cochere on thin metal columns (groups of three at outer
corners) on concrete islands, fascia lettering not modelled; garage doors
metal shiplap, inner bays converted (pedestrian entry south, window/office
north), expanded bay south wing end, paired windows north wing end; rear
paired windows + slit windows, basement rear entry, rear shed dormer four
bays, centred brick chimney; gable ends paired small windows, cornice
returns; wings rear four window bays each. Noncontributing garage behind,
flagpole, paving not modelled.
Match: named 'United States Customs and Border Protection', score 36.6,
3.4m, 272.4m2 complex outline 40m long axis NW-SE. Anchor = ring vertex-mean.
Frame u SE along long axis (ang -45), v NE to front/porte-cochere.

Chosen GERS `906913ef-1745-487f-a744-49516e01ecf7` v3, score 36.6, 3.4m from
NRHP point, 272.4m2, sources ['OpenStreetMap']. Identity: certain: Overture name United States Customs and Border Protection, 40m NW-SE complex outline; porte-cochere roof is separate Overture polygon adf40bb8.
Anchor = footprint ring vertex-mean (-99.65858851666667, 48.99871983333333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 8.6m. Central 1.5-story eave 5.2m/ridge 8.0m, garage wings eave 3.6m/hip 5.4m, chimney 8.6m from Section 7 + form; Photos PDF not digitized, text-only. No Overture height. Porte-cochere modelled per text, extends NE beyond chosen footprint (separate Overture roof polygon).
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (re-judge pending)

Addressing judge's largest discrepancy (materials conflation + unconverted
inner bays): garage wings given painted metal-clapboard material distinct
from brick centre/kiosk, porte-cochere roof flat light membrane with dark
fascia lettering band and concrete islands, brick chimney enlarged;
innermost bays converted (south pedestrian entry, north window/office),
remaining garage doors light shiplap with panel lines; rear shed dormer
raised to four clear bays, basement rear entry + steps added, concrete
sills under jack-arch end bays. Regression check vs stage-3: bay rhythm
preserved. Quality verdict/front matter unchanged — re-judge pending.
