---
nrhp_ref: '85002088'
name: Union County Jail
state: georgia
county: union
city: Blairsville
address: Blue Ridge Rd.
gers_id: d2e99f6c-a2a5-4a53-8e13-3085aa11ba5d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -83.9597168
lat: 34.87584655
eave_height_m: 6.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002088.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002088.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002088
sculpt: sculpt.py
anchor:
  lon: -83.9597168
  lat: 34.87584655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a0cecb176afd54c068f283a91c70414046ae40996bfd54c06c89a6fd20704140b58828266ffd54c056af6c301e704140576f1e986dfd54c0c449f5f818704140ab7015d56cfd54c0407f468e19704140163e117a6cfd54c0d0f7ae9c187041405fc834e469fd54c0feff498d1a704140e1eb6b5d6afd54c0fd5536621c704140a0cecb176afd54c068f283a91c704140
  bbox:
  - -83.959909
  - 34.8757511
  - -83.9595881
  - 34.8760068
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002088 — Union County Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 3/4/4/4/2 = 3.40 HELD, footprintProblem too-big (500.8 m2 merged).

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1934 two-story rock/stone jail, raised mortar on front facade, one-story porch across front on square tapered wood columns set on square rock piers, hipped asphalt-shingle roof with vented (wide) eaves, three entrances with original/screen doors to side rooms and central hall, first-floor 6/6 windows, barred second-floor windows, one-story frame wing added to rear, sloping lot with unfinished basement at rear (Photos 1-3 viewed: front, side/rear frame wing with exterior stair, rear).

## Match decision

Chosen GERS `d2e99f6c-a2a5-4a53-8e13-3085aa11ba5d` v1, score 90.0, dist 0.0 m,
area 500.8 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 73.7; 23.6x23.7m outline (500.8m2) is far larger than the historic stone block + frame wing in 1984 photos — merged/enlarged rear footprint (later city-hall era), flagged identity_held for footprint, not identity. Front porch strip in outline matches documented porch.
Anchor = footprint ring vertex-mean (-83.9597168, 34.87584655), never the NRHP point
(-83.95979168499997, 34.875881425000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 24.4°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, cupola/tower details as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 3/4/4/4/2 = 3.40 HELD, footprintProblem too-big (500.8 m2 merged). Largest discrepancy: rear frame wing full footprint width vs narrower offset wing in Photos 2-3.
5. Fix (stage-5, = candidate): rear wing shrunk to narrower offset wing (u -11.0..0.5 vs -12.6..9.4, windows reduced to match), accepting footprint under-fill; merged footprintProblem too-big remains. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 6.4 m / total 8.4 m from nomination form and photo
proportion (see sculpt.py SPEC note). Palette WALL [0.55, 0.5, 0.44, 1], ROOF [0.3, 0.3, 0.32, 1],
texture ashlar. Gaps/inference: Rear frame wing shrunk in stage-5 to narrower offset wing per 1984 photos, footprint under-filled; Barred windows modelled as dark openings, bars not modelled. Basement on slope not modelled.
Unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — georgia/union/85002088

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga14 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 3/4/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: rear frame wing is modelled across the full footprint width, whereas Photos 2-3 show a narrower offset one-story wing behind the stone block; the 500.8 m2 footprint is merged/enlarged beyond the historic building
footprintProblem: too-big

Section 7 + Photos 1-3 viewed. Two-story rock/stone jail block, one-story front porch on square tapered columns over square rock piers, three entrances, first-floor 6/6 windows, dark barred second-floor windows, hipped asphalt roof with wide vented eaves and chimney all match the front photo well. Stone ashlar palette correct; bars and sloping-lot basement not modelled (flagged). Identity is certain (score 90, point-in-footprint) but footprint fit is 2: the outline is far larger than stone block plus frame wing, and staying footprint-rooted forced the oversize full-width rear wing.
Regression/detail check: porch columns/piers evenly spaced, window rhythm regular, chimney present, no signage invented. Fix-round note: shrink rear wing to the photographed offset width and accept footprint under-fill, or rematch to a tighter footprint.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga14 Section 7 and Photos 1-3, rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 4/4/4/4/2 = 3.60
Verdict: HELD
Largest discrepancy: 500.8 m2 footprint is merged/enlarged beyond the historic building, so the corrected narrower offset rear wing now under-fills the footprint; window bars and sloping-lot basement are not modelled
footprintProblem: too-big

Stage-5 fix verified in code/README: rear frame wing shrunk to the narrower offset wing in Photos 2-3 (windows reduced to match), accepting footprint under-fill. Two-story rock/stone jail block, front porch on square tapered columns over square rock piers, three entrances, first-floor 6/6 windows, dark barred second-floor windows, hipped asphalt roof with wide vented eaves and chimney match the front photo well; stone palette correct. Identity certain (score 90, point-in-footprint) but footprint fit stays 2, so the pass bar (footprint>=3) fails despite the improved mean.
Regression/detail check: porch columns/piers evenly spaced, window rhythm regular, chimney present, no signage invented; no regression vs stage-3.
