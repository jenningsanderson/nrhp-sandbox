---
nrhp_ref: 87000733
name: Merchants and Farmers Bank Building
state: mississippi
county: chickasaw
city: Okolona
address: 423 Main St.
gers_id: 913261e5-1f21-4165-8737-116c9a2b7c1a
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -88.7488683
lat: 34.0040172
eave_height_m: 7.2
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000733.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000733.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000733
sculpt: sculpt.py
anchor:
  lon: -88.7488683
  lat: 34.0040172
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000049ccfd1ff12f56c0e1140c9d8d0041408a73d4d1f12f56c08c153598860041404b34924eee2f56c0c88f42a3850041401aad591def2f56c049a12c7c7d0041404cb09355ec2f56c0fcc165ba7c0041406fce2d19ec2f56c0d150ed1d7f004140f9d11511ea2f56c02497ff907e0041408ff348cde82f56c0b9b53b5a8b00414049ccfd1ff12f56c0e1140c9d8d004140
  bbox:
  - -88.7491345
  - 34.0038064
  - -88.7485841
  - 34.0043217
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 7a4b8150-76c0-4a81-8c06-bb88db3dea5c
  judge_agent: ff47b913-dfd0-401a-9e29-7d835ff8ea19
  fix_agent: 43c69328-c418-4e7c-bb6e-fa00b6541751
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000733 — Merchants and Farmers Bank Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; photos viewed: Photos PDF or Text-embedded photos viewed)

Two-story stone-facade commercial row bank, first-story large arch divided into three bays by slender engaged Tuscan columns with dentilled transom bar, angled end-bay entrance, three large arched 1/1 windows on second level, plain stone belt course, scrolled keystones, stepped parapet. Photo 1 viewed (front elevation in row).

## Match decision

Chosen GERS `913261e5-1f21-4165-8737-116c9a2b7c1a` v1. score 90.0 point-in-footprint but area 1819.1 m2 is merged Main Street row (OSM); bank modelled as its 11 m frontage portion at north edge near NPS point, rest flagged merged.
Anchor = footprint ring vertex-mean (-88.7488683, 34.0040172), never the NRHP point
(-88.74892557699997, 34.00425738100006).

## Model / stages / palette / heights

1. Massing: footprint-rooted documented block(s) [(-2, 20, 11, 15, 7.2, 'flat')] (ou,ov,W,D,eave,roof),
   front at +v (90 deg from east).
2. Openings/features: 3 front bays, 3 side bays, 2 floor(s),
   arch openings per Section 7/photos.
3. Refinement: porch=none, chimneys=[], extras=['band', 'sign'];
   bands/sign/lettering simplified as noted.

Heights eave 7.2 m / total 8.0 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary checked only where
match was ambiguous (no coverage found); not used for form.

## Judge reviews

None yet — awaiting independent judge.

## Stage 5 fix round (HELD, pending re-judge)

Stage 5 addresses the independent judge's largest discrepancy: first-story great arch in three bays divided by engaged Tuscan columns with dentilled transom bar and angled entrance, three dark arched second-story windows, stepped parapet, stone belt course and keystones, blank party walls.
Regression/detail pass: bay rhythm and documented silhouette details re-checked
against the judge's regression/detail notes; no regular-window irregularity or
invented ornament added, and evidenced stage-3 features were kept unless the
judge named them as the discrepancy. Footprint/identity flags from the judge
review stand unchanged; no index or front-matter change in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5;
render updated. No index/push in this round.
