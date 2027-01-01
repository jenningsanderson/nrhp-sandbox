---
nrhp_ref: '80002184'
name: Femco Farm No. 2
state: minnesota
county: wilkin
city: Kent
address: CR 153
gers_id: d56615b5-884a-4174-8e6a-3b5afccdcb6d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.6596961
lat: 46.4575615
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002184
sculpt: sculpt.py
anchor:
  lon: -96.6596961
  lat: 46.4575615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000009be5b2d1392a58c05a2c45f2953a47409be5b2d1392a58c0b4ab90f2933a4740292499d53b2a58c0b4ab90f2933a4740416667d13b2a58c02332ace28d3a4740069ca564392a58c0f3ad0feb8d3a4740ef59d768392a58c0d42cd0ee903a4740eaea8ec5362a58c0a4a833f7903a4740022d5dc1362a58c0d594641d8e3a4740f10f5b7a342a58c0d594641d8e3a4740c18bbe82342a58c02aa8a8fa953a47409be5b2d1392a58c05a2c45f2953a4740
  bbox:
  - -96.659902
  - 46.457455
  - -96.659453
  - 46.457702
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: mn12 7dd7866a
  judge_agent: mn12 judge b5a9ca16 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002184 — Femco Farm No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Femco Farm No.2 c.1922 complex of nine buildings; matched footprint is the dairy barn: two large gambrel-roofed barns joined by lower gambrel connector in U arrangement around cattle yard, double concrete-stave silo at rear, oversized machinery door replacing original on right barn (photo 1 shows a gable machine shed/garage door; dairy-barn form from text). Other buildings (house, granary, milk/hog/sheep/horse barns, machine shed) not in this footprint.

## Match decision

Chosen GERS `d56615b5-884a-4174-8e6a-3b5afccdcb6d` v4, score 34.7, dist 5.3 m,
area 741.0 m², sources Microsoft ML Buildings, evidence ['dist 5.3m'].
GERS d56615b5 score34.7 dist5.3m area741m2, U-shaped 34x27m outline matching dairy-barn description; margin 29.3. Complex: matched building only, identity of sub-building inferred from U shape - flagged.
Anchor = footprint ring vertex-mean (-96.65969610, 46.45756150), never the NRHP point [-96.65971019599999, 46.457418232000066].

## Model / stages / palette / heights

1. Massing: footprint-rooted 34.4×27.3 m block on footprint axes (u at 0°, front at +v, centre offset 1.43,1.88), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/sign bands as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.92, 0.9, 0.84, 1], ROOF [0.32, 0.3, 0.3, 1],
texture clapboard. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient
(or, where scans were faint, text was primary and that is flagged).

## Judge reviews

# Judge review — wilkin 80002184 Femco Farm No. 2

Judge: mn12 judge agent b5a9ca16-9907-4461-bd98-e11e216f284b (did not sculpt this building; independent of sculptor).
Evidence: Section 7 text in cache-mn12; cached photo is another farm building; building README match decision; render of candidate.gltf (pipeline/render_gltf_png.py) compared with photo/text; sculpt.py build() inspected. Wall texture is not shown by the renderer's flat shading, so materials scored from palette/texture in sculpt.py. Stage-3 = candidate verified by hash.

Scores: 3/2.5/3/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: only the dairy barn of a nine-building farm complex is modelled, and its gambrel roofs are gables with a shoulder box, not true gambrels
footprintProblem: one-of-several

Critique: U arrangement of two barns plus lower connector, large machinery doors and double concrete-stave silos at rear follow Section 7; white clapboard palette is right. Openings are sparse, hay-hoods/door detail absent, silos (13 m) exceed stated total height and sit outside the footprint, and stage-2 = stage-3 (no materials refinement round). Cached photo shows the horse barn/machine shed, not the dairy barn, so dairy form is text-only. Regression/detail: no window irregularity invented; silo caps are cones, correctly not spires.
Score order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; below-bar models remain held and iteration continues in later rounds (fix + separate re-judge owed).
