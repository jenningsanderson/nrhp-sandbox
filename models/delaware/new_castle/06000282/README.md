---
nrhp_ref: 06000282
name: Wilmington Club
state: delaware
county: new_castle
city: Wilmington
address: 1103 N. Market St.
gers_id: 42b991f8-c1bf-45ef-9d53-8c246ec037ac
overture_version: 2
status: finished
lon: -75.54740808
lat: 39.74705415333334
eave_height_m: 12.0
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000282.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000282.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000282
anchor:
  lon: -75.54740808
  lat: 39.74705415333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000778192020be352c09c525e2ba1df4340d00e13680be352c06d301eef9fdf4340361fd7860ae352c0d257eb1f9fdf434030174c570be352c06865b1039ddf43401a434afd06e352c052d32ea699df4340eb1d6e8706e352c07519a31a9bdf4340b624517905e352c04681994a9adf4340f2fd1e0604e352c07fa1478c9edf434038e9c77006e352c025f4e967a0df4340f198261106e352c06625f785a1df43408a236afd08e352c0be0864c0a3df43406c7dec8909e352c0241cc418a2df4340485cb68c0ae352c0c427f801a3df43404814ff1c0be352c00dc68844a1df4340778192020be352c09c525e2ba1df4340
  bbox:
  - -75.5475712
  - 39.7468765
  - -75.5471206
  - 39.7471848
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 06000282 — Wilmington Club

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement); stage-3 = candidate, pending judge.
Status held (not yet judged).

## Evidence

NPS Text Sec.7 + Photos viewed (facade/entry/grounds). Italianate John Merrick House, 1864: "the original three-story building is brownstone with rusticated quoins. The five-bay facade is symmetrical, consisting of a central, first floor entry bay flanked by two windows. A flat roof with overhanging eaves and an elaborate bracketed and denticulated cornice tops the building"; "Four large, interior brick chimneys pierce the roof"; elongated round-arched 1F windows opening "onto shallow brownstone balconies", belt course between 1F/2F, raised central entry up a granite stair; "large additions to the rear" incl. 1966 red-brick common-bond block with "simple stone coping and a tall arched window in the stair tower", one-story south addition.
No Mapillary used; nomination evidence sufficient.

## Match decision

Top candidate accepted (score >= 34 rule): GERS 42b991f8-c1bf-45ef-9d53-8c246ec037ac v2,
score 56.0, dist 6.0 m, area 786.3 m2,
Overture height 10.660380363464355, name "The Wilmington Club",
evidence ['dist 6.0m', "name-sim 0.88 'The Wilmington Club'"], sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity confidence: confident — Overture name 'The Wilmington Club', 6.0 m from NRHP point, footprint plan (main block + irregular rear additions) matches Sec.7.
NRHP point [-75.54705256199998, 39.74701402000005] (never the anchor). Anchor = footprint ring
vertex-mean (-75.54740808, 39.74705415333334), unverified.

## Model / stages / heights

1. Massing: 3-story brownstone main block (u9.3..23.3 x v-7.8..8.4 in ANG=-27 frame, facade at max u facing Market St) with flat roof, cornice+brackets, belt course, quoins, balconies, entry stair, 4 chimneys; lower rear addition blocks and 1-story south strip fill the remaining footprint.
2. Openings/features: doors/windows/bays per Sec.7 and photos above.
3. Materials/refinement: palette/texture, trim bands, cornices,
   chimneys, dormers/porches as documented; lettering not modelled.

Eave 12.0 m, total 13.4 m (see sculpt.py SPEC note).
Unseen elevations follow the documented bay rhythm.

## Uncertainties

Addition block heights (4.2/7.6/8.8 m) and internal splits inferred from footprint steps and text, not measured; side/rear fenestration simplified per text ('greatly simplified'); carved ornament represented by trim/brackets only. Render checked: facade arches/balconies/stair read; painter-sort shards on large wall triangles are a renderer artefact.

## Judge reviews

# Judge review — 06000282 (Delaware New Castle tranche NJ2, wave 1)

Separate critical judge; did not sculpt this model. Evidence: README.md + sculpt.py, cached nomination text/photos in cache-NC2, candidate.gltf rendered with pipeline/render_gltf_png.py into judge-scratch-NJ2/ and viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean >=3.5, none <3, footprint >=3).

Final scores: 4.0/4.0/3.5/3.5/4.0 = 3.8
Verdict: PASS
Largest discrepancy: Rear/south additions share the main block's brownstone material; the 1966 red-brick rear block is not distinguished and addition heights are inferred.
footprintProblem: none
Identity confidence: confident

Justification: Massing: 3-story flat-roof main block with overhanging cornice dominates lower rear and 1-story south additions, matching Sec.7/photos. Openings: regular symmetrical 5-bay facade, central arched entry, elongated round-arched windows on all floors, simplified sides. Features: bracketed cornice, belt course, facade quoins, shallow balconies with rails, granite stair and four interior chimneys present; carved door/window surrounds and cresting only suggested. Materials: brownstone ashlar palette and dark flat roof correct for main block, pale trim too light vs brownstone trim, additions not red brick. Footprint: exact Overture name, 6.0 m, main-plus-irregular-rear plan fills footprint. Render painter-sort shards on large wall triangles are a renderer artefact, not geometry; wall texture is ignored by the flat renderer, palette judged from sculpt.py SPEC.
