---
nrhp_ref: '83002313'
name: Vineyard, Charles C., House
state: idaho
county: jerome
city: Eden
address: SW of Eden
gers_id: d17714ba-c57e-4e4d-9e85-f36e4400ab25
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.3274601
lat: 42.5912604
eave_height_m: 3.2
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002313.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002313.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002313
sculpt: sculpt.py
anchor:
  lon: -114.3274601
  lat: 42.5912604
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a1acce20f4945cc047ad307daf4b4540cae3c4b2f4945cc0ca2f2878af4b45407d0162b7f4945cc02fdbf3a1b04b4540cf55a98ff6945cc023a30392b04b4540b2e0d979f6945cc031d92e23ab4b45406bf5300ff4945cc04f4efe38ab4b4540a1acce20f4945cc047ad307daf4b4540
  bbox:
  - -114.3275489
  - 42.5911602
  - -114.3273962
  - 42.5913279
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002313 — Vineyard, Charles C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (northeast porch; south gable front). 1920 L-shaped one-story house, rear approx 30ft wide, right wall approx 44ft extended by outset porch approx 10ft wide extending 24ft along right front, front wall approx 38ft, L section approx 20ft wide outset 8ft, shingled gable with cross gable over L, double-gable facade effect, five gables with brackets/bargeboards, tall outset battered stone chimney with pointed top centred left gable, small rear interior chimney, shingles in porch/gables above stone walls, square porch columns, concrete stoop, decorative horizontal casement right of front door, double-hung windows some paired, white-painted wood, small almost-black round-faced rubble.

## Match decision

L/notched outline 12.5x18.5m at 5.9m; documented house inset in south portion, north remainder low plinth, never filled. Chosen d17714ba-c57e-4e4d-9e85-f36e4400ab25 v4 score 34.1,
dist 5.9 m, area 210.3 m2. Anchor = footprint ring
vertex-mean (-114.3274601, 42.5912604), never the NRHP point (-114.32747200099999, 42.59138076800008).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.2 m / total 6.1 m from nomination form,
documented dimensions and photo proportion. Wall [0.2, 0.17, 0.15, 1], roof
[0.45, 0.36, 0.28, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Five-gable complexity simplified to main+cross+porch gables; battered chimney simplified.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002313 Vineyard, Charles C., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 3
- materials/color: 3
- footprint fit: 2
- mean: 2.80

## Verdict
HELD

## Largest discrepancy
Five documented gables with brackets/bargeboards simplify to main+cross+porch gables on a chunky L mass, porch columns/decorative casement weak, north outline remainder plinth.

## footprintProblem
too-big

Tall outset battered stone chimney with pointed top, cross-gable/double-gable facade effect and almost-black rubble walls match photos; documented house inset in 12.5x18.5m outline caps footprint fit.

## Fix note
Fix round (stage-5): porch gable and rear cross gable added (five-gable read), brackets along porch/rear eaves, square porch columns, decorative horizontal casement widened. Footprint cap too-big (inset + north plinth) unchanged.

Final scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: North remainder plinth is a large cream tail in plan/iso, and east porch wall/columns remain weak.
footprintProblem: too-big
Porch and rear cross gables give a five-gable read with eave brackets, square porch columns and widened decorative casement; tall battered pointed chimney, cross/double-gable effect and near-black rubble match photos. Slab tail still dominates enough to keep the too-big cap.
