---
nrhp_ref: '82000367'
name: Koski, Charles, Homestead
state: idaho
county: valley
city: McCall
address: SE of McCall
gers_id: 8ce5611c-05ed-47f8-a4fc-9878222bb036
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.08517979999999
lat: 44.887593800000005
eave_height_m: 5.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000367.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000367.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000367
sculpt: sculpt.py
anchor:
  lon: -116.08517979999999
  lat: 44.887593800000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007d772b4b74055dc0fcc22b499e7146407d772b4b74055dc0e1455f419a7146408a592f8672055dc0e1455f419a7146408a592f8672055dc0fcc22b499e7146407d772b4b74055dc0fcc22b499e714640
  bbox:
  - -116.085223
  - 44.88752
  - -116.085115
  - 44.887643
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000367 — Koski, Charles, Homestead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

Hewn-log two-story home 28x42 ft, 5.5x29 ft porch on east side, eight rooms, doors east and west, sixteen windows, granite rock foundation, asphalt-shingle roof and walls, west porch reduced. Photo: shingled long facade, small gabled entry porch with steps, tall steep shingle roof, brick chimney near ridge, regular sash windows both floors.

## Match decision

Chosen point-in-footprint candidate score 90, area 115.8 m2, 8.5x13.6 m vs documented 8.5x12.8 m house (porch within/against footprint). Rejected 372.7 m2 merged block 12.6 m away (barn/complex scale) and small outbuildings.
Anchor = footprint ring vertex-mean (-116.08517979999999, 44.887593800000005), never the NRHP point
(-116.08518543399998, 44.88753889700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.5x13.6 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 5.6 m / total 8.3 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.45, 0.38, 0.3, 1], roof [0.62, 0.58, 0.5, 1], accent [0.85, 0.82, 0.74, 1], texture shingle.
Gaps: Sixteen windows distributed per text count and photo rhythm; west porch extent text-only. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: East 5.5x29 ft porch rebuilt open: deck, five posts, rails and full-length shed porch roof seated on house wall, east door on house wall behind porch, centre steps; brick chimney/foundation colours corrected (granite-grey band, brick accent), plain dark sash. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 82000367 — Koski, Charles, Homestead

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: East 5.5x29ft porch is modelled as a solid enclosed 1.7x8.8m wall block with only a central entry gable and no full porch roof/open bays; photo shows a small gabled entry porch on a shingled long facade.
footprintProblem: none — point-in-footprint score 90, 8.5x13.6m vs documented 28x42ft (8.5x12.8m) house, porch against outline

Sixteen windows in regular two-floor rhythm and east/west doors match the count in Section 7, steep shingle gable and chimney placement are right; chimney/foundation band are cream accent (not brick/granite) and shingle texture is plain colour.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 3/4/4/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Open east porch (deck, five posts, rails, full shed roof), brick chimney and granite-grey foundation band fix the solid-block porch, but the full-length shed porch contradicts the photo's small gabled entry porch and extends ~2.0 m beyond the 8.5 m house width/outline; shingle walls/roof remain plain colour/texture.
footprintProblem: none — point-in-footprint score 90, 8.5x13.6 m vs documented 28x42 ft (8.5x12.8 m) house; porch roof/deck protrude beyond outline, so footprint 3 not 4; no merged/unsure/too-small cap
Regression: No regression vs stage-3 (3/4/3/3/4): features improved, footprint corrected down for porch protrusion; mean unchanged.
