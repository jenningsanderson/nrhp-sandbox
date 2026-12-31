---
nrhp_ref: '86001150'
name: IOOF Building
state: arizona
county: mohave
city: Kingman
address: 208 N. Fifth St.
gers_id: 491d3224-8653-40ae-bf35-bacb6bf47627
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.0507539
lat: 35.189739
eave_height_m: 7.0
total_height_m: 8.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001150
sculpt: sculpt.py
anchor:
  lon: -114.0507539
  lat: 35.189739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e0826c593e835cc00e0176244d984140f7be02e23f835cc073f4f8bd4d984140cd22145b41835cc0a8b68ab443984140b6e67dd23f835cc043c3071b43984140e0826c593e835cc00e0176244d984140
  bbox:
  - -114.050864
  - 35.1895479
  - -114.0506805
  - 35.1898725
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001150 — IOOF Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1912 IOOF Building, Mission Revival influence, 2 stories, reinforced concrete/stucco, flat roof with Mission Revival parapet, round-arched 2nd-story and rectangular 1st-story windows, central single entry flanked by discrete windows, pilasters and double string course along parapet, prism glass in arch of 2nd-story windows, crested pilaster caps (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `491d3224-8653-40ae-bf35-bacb6bf47627` v1, score 34.7, dist 5.3 m,
area 304.9 m², sources ['OpenStreetMap']. chosen idx1 score34.7 d5.3m area304.9, N-S rect 8.8x34.9 fitting 25x105ft plan fronting Fifth St; top candidate a58dc4 (E-W 35.8x10, name-sim Shift Training) rejected wrong orientation/building.
Anchor = footprint ring vertex-mean (-114.05075390, 35.18973900), never the NRHP point
(-114.05090869599996, 35.18961645300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8×32.0 m block on footprint axes (u at -13.6°,
   front at +v), flat roof, 2 floor(s), eave 7.0 m / total 7.9 m.
2. Openings/features: front bays [0.25, 0.75], door at t=0.5, 6
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (none), documented features in sculpt.py Stage 3,
   foundation band; wall texture stucco, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): front pilasters with crested caps, double string course, stepped shaped Mission parapet, rectangular 1st / arched 2nd windows. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001150 IOOF Building

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001150-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Mission Revival parapet, pilasters, string course and crested caps — the defining facade ornament — are essentially absent
footprintProblem: none

## Critique
2-story stucco IOOF, flat roof, Mission parapet, round-arched 2nd-story / rectangular 1st-story windows, central entry. Render long block with arched side windows fits footprint (8.8x32m vs c.105x30ft) but front parapet ornament missing and roof reads dark slab.

## Regression / detail check
Arched openings regular; silhouette loses shaped parapet; no signage modelled (acceptable) but pilaster rhythm absent.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001150-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: Mission parapet/pilasters/string course added at narrow front but barely legible; long side openings small and rear half blank
footprintProblem: none

### Critique
Flat-roof long block fits footprint and arched 2nd/rectangular 1st windows present; stepped shaped parapet, pilasters with crested caps and double string course exist at far front. Stucco palette credible, roof dark slab.

### Regression / detail check
No regression; arched bays regular. Silhouette still loses shaped parapet from most angles; no signage invented.
