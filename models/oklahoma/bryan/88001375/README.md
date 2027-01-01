---
nrhp_ref: '88001375'
name: Williams, Robert Lee, Public Library
state: oklahoma
county: bryan
city: Durant
address: Fourth and Beech Sts.
gers_id: 0ba0d622-1536-471f-b409-988496dce521
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.37881902
lat: 33.99339044
eave_height_m: 4.9
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001375.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001375.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001375
sculpt: sculpt.py
anchor:
  lon: -96.37881902
  lat: 33.99339044
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b7c4db943c1858c0b4a041542bff4040a3d414b7401858c0e9dbdd5e2dff4040f6590aed411858c093382ba226ff4040979c24a7401858c08748f20126ff4040685da3e5401858c06a357fa724ff40409e6230da3e1858c0c4f649a423ff404045ecb8863e1858c0b10f577325ff4040b8c777ce3b1858c0533b681b24ff4040891865ec3a1858c068c7b20529ff404052e5c5d33c1858c0448f73f629ff4040b7c4db943c1858c0b4a041542bff4040
  bbox:
  - -96.3790238
  - 33.9932752
  - -96.3785964
  - 33.9935721
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001375 — Williams, Robert Lee, Public Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1936 WPA Robert Lee Williams Public Library single-story L-shaped 82x52 ft with 25x27 ft extension, native limestone blocks + buff brick rear, flat roof parapets, singly placed metal casement windows to ceiling height, decorative frieze above windows, pilasters between windows/beside front entry, Art Deco; photos show long limestone front, tall narrow windows, central entry.

## Match decision

Chosen GERS `0ba0d622-1536-471f-b409-988496dce521` v2, score 35.6, dist 4.4 m,
area 819.3 m², sources OpenStreetMap, Microsoft ML Buildings.
score 35.6 dist 4.4 m footprint 819 m2 35.5x28.5 m larger than nomination L (approx 460 m2) merged/extension; footprint complex.
Anchor = footprint ring vertex-mean (-96.37881902, 33.99339044), never the NRHP point
(-96.37905141199997, 33.99342934300006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 35.5×28.5 m block (centre offset 0.4,1.59 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.9 m / total 5.7 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): flat parapet cap, ceiling casements, frieze, pilasters. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 88001375 Williams, Robert Lee, Public Library
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: footprint 819m2/35.5x28.5m larger than nomination L approx 460m2 merged/extension; flat parapet roof renders as pyramid and ceiling-height casements/frieze/pilasters tiny
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Single-story limestone library mass and central entry suggested, but Art Deco pilaster/frieze hierarchy and tall narrow windows do not read. Complex footprint.
Regression/detail check: Windows regular singly placed, no spurious dormers/chimney; parapet/frieze detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: footprint 819m2/35.5x28.5m larger than nomination L approx 460m2 merged/extension; flat parapet roof renders as pyramid and ceiling-height casements/frieze/pilasters tiny
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (flat parapet cap, ceiling casements, frieze, pilasters). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
