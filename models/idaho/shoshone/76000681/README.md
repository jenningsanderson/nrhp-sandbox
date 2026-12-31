---
nrhp_ref: '76000681'
name: Northern Pacific Railway Depot
state: idaho
county: shoshone
city: Wallace
address: 219 Sixth St.
gers_id: 061ab259-27f9-420c-bb42-04dc1b78c832
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.9236042
lat: 47.47324173
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76000681
sculpt: sculpt.py
anchor:
  lon: -115.9236042
  lat: 47.47324173
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000004023224619fb5cc0084ec7ad93bc4740d49409641bfb5cc04e7e8b4e96bc4740f1ec97f41cfb5cc0d8254ffe93bc47409ea685811dfb5cc0f0390bd693bc47407ab6fde11dfb5cc0c02b387293bc4740628b38f81dfb5cc03890e4a892bc4740e5c814bd1dfb5cc00e87003b92bc47402c4a647a1dfb5cc038aa89f491bc474010dbccd71bfb5cc0c2db831090bc47404023224619fb5cc0084ec7ad93bc4740
  bbox:
  - -115.9237042
  - 47.4731465
  - -115.9234176
  - 47.473337
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 4.0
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

# 76000681 — Northern Pacific Railway Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

1901 two-story brick-and-concrete Chateau-style depot: cut-stone banding, brick first story, stuccoed concrete second story, pent roof between stories on south and east, three-story tower at southeast corner with conical roof and finial, doors with transoms south and east, sash windows with brick segmental arches, 6/1 second-story lights, tower third story small paired sash, wood coping on modillions, Tudoresque vertical molding. Photo: steep hip roof, round-corner tower with conical cap, pent-roof awning over platform facade, chimney.

## Match decision

Chosen top candidate score 49, dist 7.2 m, name 'Northern Pacific Depot Railroad Museum', area 230.1 m2. Rejected Sixth Street Melodrama candidate (road-name only, 66.6 m). Footprint is rotated approx. 46 degrees; model frame follows footprint long axis, tower at the +u/-v corner (southeast in text terms).
Anchor = footprint ring vertex-mean (-115.9236042, 47.47324173), never the NRHP point
(-115.92340876599997, 47.47316985400005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5x11.0 m form on footprint axes
   (u at 46°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 6.4 m / total 10.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.62, 0.34, 0.26, 1], roof [0.3, 0.27, 0.25, 1], accent [0.82, 0.76, 0.64, 1], texture brick.
Gaps: Exact plan jogs of footprint simplified to main block + tower; stucco upper story represented by accent banding, single wall material. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Southeast tower shrunk to r=1.65 m seated at corner, cone and finial ending at exactly 10.6 m total (main hip ridge 9.3 m); brick first story with stucco (trim) second story and tower upper, wood coping ring with modillions, Tudoresque vertical molding, tower sash seated on cylinder chords, plain dark sash. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 76000681 — Northern Pacific Railway Depot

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

Scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Southeast tower is an oversized silo (4.7m diameter) with cone/finial to 13.1m against 10.6m stated total, dominating the 15.5x11.0m block; stuccoed-concrete second/third stories are modelled in the same brick as the first story.
footprintProblem: none — named 'Northern Pacific Depot Railroad Museum' outline, score 49 at 7.2m, 230.1m2; plan jogs simplified to block+tower, pent roofs overhang outline

Pent roofs south/east, stone banding, coping ring, finial and chimney are present and hip roof/tower silhouette is recognisable; south/east door and sash counts/placement only approximate Section 7 (tower windows on one face, segmental arches rendered as tall arches), Tudoresque molding/modillions absent.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 3/3/4/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Tower shrunk to r=1.65 m with cone/finial ending at exactly 10.6 m and brick-first/stucco-second story split, coping/modillions and Tudoresque molding added; tower now reads slightly undersized against the photo's prominent three-story southeast tower, the dark hip roof dominates, rear openings are sparse and tower sash/segmental arches remain approximate.
footprintProblem: none — named 'Northern Pacific Depot Railroad Museum' outline, score 49 at 7.2 m, 230.1 m2; plan jogs simplified to block+tower, pent roofs overhang outline; no cap
Regression: No regression vs stage-3 (3/3/3/3/3): features/materials improved, mean still below 3.5.
