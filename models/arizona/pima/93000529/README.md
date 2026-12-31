---
nrhp_ref: '93000529'
name: Lowell Ranger Station
state: arizona
county: pima
city: Tucson
address: Off Sabino Canyon Rd. NE of Tucson, Coronado NF
gers_id: aca41f0e-516a-470c-90eb-15ec4e873113
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive nearest, residence of 3-building
  station'
lon: -110.81814387
lat: 32.31104443
eave_height_m: 3.7
total_height_m: 4.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000529.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000529.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000529
sculpt: sculpt.py
anchor:
  lon: -110.81814387
  lat: 32.31104443
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b36ac6585cb45bc0306c2810d1274040b89a2b395db45bc0183ec7ecd1274040351598045eb45bc00d26b49bcf274040ef9c1cf45bb45bc0c0a84995cd2740404e91e80a5bb45bc042959a3dd02740408fd9fe3a5cb45bc0a7406667d1274040b36ac6585cb45bc0306c2810d1274040
  bbox:
  - -110.8182384
  - 32.3109614
  - -110.8180568
  - 32.3110939
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive nearest, residence of 3-building
    station'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000529 — Lowell Ranger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text Section 7 + Photos viewed. Lowell Ranger Station 1934-37, three Pueblo Revival stuccoed-adobe buildings; modelled residence (standard plan A-14): flat roof decorative parapet, east open porch and west enclosed porch with peeled-log beams, south concrete patio with low wall and two French doors, deeply set windows with awnings in photos; office SE and garage NW excluded.

## Match decision

nearest 14.2m area 134.2m2, score 25.8 assumptive <=25m; residence assumed (faces east as documented), identity_held complex. Chosen GERS `aca41f0e-516a-470c-90eb-15ec4e873113` v2, score 25.8, dist 14.2 m,
area 134.2 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean
(-110.81814387, 32.31104443), never the NRHP point (-110.81835831599994, 32.31094563100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15×11 m modelled block on footprint axes
   (u at -30°, front at +v), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/parapets, porches, chimneys and defining features as documented;
   lettering not modelled (blank sign bands where documented).

5. Fix round (judge HELD 3.5/3/3/3.5/2.5, residence-identity cap unfixable): vigas and awning accent-black -> wood (roof) tone, awning moved over recessed entry door; porch slab proportioned (narrower/shallower, roof tone); south patio low wall moved to French-door side. Regression vs stage-3: parapet blocks, enclosed porch, openings unchanged.

Palette wall [0.82, 0.72, 0.56, 1] / roof [0.5, 0.46, 0.4, 1] / dark-glass accent [0.08, 0.11, 0.14, 1], texture stucco.
Heights eave 3.7 m / total 4.5 m — Eave 3.7m/total 4.5m: one story + decorative parapet, photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient (or, where text not digitized, photos).

## Judge reviews

# Judge — 93000529 Lowell Ranger Station

Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: residence identity assumed among the three station buildings (assumptive nearest 25.8, 14.2 m); office/garage excluded
footprintProblem: wrong-building

## Critique
Flat-roof Pueblo Revival residence, decorative parapet blocks, east open porch, west enclosed porch, French doors, awning and stucco palette are attempted. Porch roof is an oversized dark slab, south patio low wall is placed on the wrong side in render, and vigas/awning use dark-glass accent — accent misuse. Photo front is plainer, with recessed entry/awning.

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front + opposite renders of candidate.gltf compared with nomination Section 7/photos in cache-az7-4 and README match notes. Renderer ignores wall texture color, so palette scored from sculpt.py/README; painter-sort bowtie shards distinguished from geometry as noted.

## Regression / detail check
Regression/detail: porch attached but over-scaled; bowties painter-sort. Flat roof pale inset; no unevidenced chimney/dormer/signage. Accent-black vigas/awning should be wood/trim.

## Re-judge (stage-5 candidate, independent)

Final scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: residence identity assumed among the three station buildings (assumptive nearest 25.8, 14.2 m); office/garage excluded
footprintProblem: wrong-building

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5) front + opposite renders compared with nomination Section 7/photos in cache-az7-4, README palette and stage-3 renders. Renderer ignores wall texture color, so palette/openings scored from sculpt.py/README too; painter-sort bowtie shards distinguished from geometry.

Vigas and awning are now wood tone not accent-black, the awning sits over the recessed entry, and the south patio low wall is on the French-door side. However the east porch roof still reads as an oversized dark slab in both views, so features do not rise. Flat-roof Pueblo Revival residence, decorative parapet blocks, enclosed west porch and stucco palette remain; identity cap unchanged.

## Regression / detail check (re-judge)
Regression/detail: vs stage-3, accent misuse fixed and patio wall corrected with no massing loss; bowties painter-sort. No unevidenced chimney/dormer/signage.
