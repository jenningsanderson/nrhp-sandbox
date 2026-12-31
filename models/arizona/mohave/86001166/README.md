---
nrhp_ref: '86001166'
name: Saint Mary's Catholic Church
state: arizona
county: mohave
city: Kingman
address: Third and Spring Sts.
gers_id: 5f5432ed-2c70-446f-aa09-2cf026e28777
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.05382927
lat: 35.19209997
eave_height_m: 4.6
total_height_m: 9.95
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001166
sculpt: sculpt.py
anchor:
  lon: -114.05382927
  lat: 35.19209997
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000003b996ec875835cc0572e0a719b984140a0e815aa76835cc02096cd1c9298414094cacae575835cc044e2790492984140834e081d74835cc0273f98ca919841401223957373835cc009cac8b4919841406c26df6c73835cc0682e26ec919841401828846973835cc044108c2892984140afc854666f835cc0eb54f99e91984140447122556f835cc0688a4a3492984140cefe40b96d835cc0cd6960f591984140bcaa58a16d835cc0aed4b3209498414098eb7e5f6d835cc059688c7b98984140eb877da76e835cc0ed8387c49898414080304b966e835cc04cfc51d4999841402cb98ac56f835cc0db125e279a98414032a770a96f835cc0696be9769b9841403672dd9472835cc0fd101b2c9c98414096a828a872835cc08151932a9b9841403039a40774835cc009771d609c9841405399bdc774835cc0fd6c3f749c9841403b996ec875835cc0572e0a719b984140
  bbox:
  - -114.0541177
  - 35.191944
  - -114.0535506
  - 35.1922746
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001166 — Saint Mary's Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix applied, awaiting re-judge.

## Evidence

1906-07 Saint Mary's Catholic Church, Mission Revival influence, 1 story 65x30ft, local tufa stone rusticated cut, stone foundation, gable composition-shingle roof boxed eaves, round-arched windows with mullions dividing top in two, 2/2 fixed below, central double doors divided with round-arched window over doors, cross atop round-arched belfry on roof at front gable end, cameo window above entry; stone from Metcalfe Quarry (inventory pp.1-2, photo NE). Text not digitized.

## Match decision

Chosen GERS `5f5432ed-2c70-446f-aa09-2cf026e28777` v2, score 53.6, dist 10.5 m,
area 1511.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score53.6 d10.5m area1511.8 named Saint Mary Catholic Church; footprint is merged modern church complex far larger than 65x30ft historic church, model historic block only, identity_held merged/too-big.
Anchor = footprint ring vertex-mean (-114.05382927, 35.19209997), never the NRHP point
(-114.05384688599997, 35.19186018800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.8×9.1 m block on footprint axes (u at 85.3°,
   front at +v), gable_v roof, 1 floor(s), eave 4.6 m / total 7.6 m.
2. Openings/features: front bays [0.22, 0.78], door at t=0.5, 4
   side bays per floor, rear openings; all openings on modelled walls only.
3. Refinement: porch (none), documented features in sculpt.py Stage 3,
   foundation band; wall texture stone, palette from evidence/photo.
   Lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Mapillary not used — NPS inventory form photo/text sufficient
or text not digitized as noted. Heights from form stories + photo proportion.

5. Fix round (stage-5): plan un-swapped to 30ft-wide x 65ft-deep nave (gable front, no broken valley), tall arched nave windows, belfry/cross and arched entry enlarged; merged complex footprint remains. Openings only on modelled walls; regression check vs stage-3: no complexity without evidence, window regularity retained.

## Judge reviews

# Judge — 86001166 Saint Mary's Catholic Church

Independent judge (did not sculpt this model), tranche az3-3 Mohave County.
Evidence: inventory form + photo in cache-az3-3/86001166-Photos.pdf (Text PDF not
digitized unless noted in critique); render of candidate.gltf via
pipeline/render_gltf_png.py compared against form description and photo.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Footprint is merged modern church complex (1511.8m2) vs 65x30ft historic church; roof geometry has broken valley at rear
footprintProblem: merged

## Critique
Mission Revival tufa-stone church, gable roof, round-arched windows, central double doors with arched window over, cross atop round-arched belfry. Render captures belfry+cross and arched bays; stone reads tan, rear roof junction malformed.

## Regression / detail check
Arches regular; cross/belfry silhouette correct (not a spire); rear roof regression.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix this model), tranche az3-3 Mohave.
Evidence: inventory form/photo in cache-az3-3/86001166-Photos.pdf (Text PDF as noted
in prior critique/README), prior JUDGE.md + README stage-5 section, render of
candidate.gltf (= rounds/stage-5.gltf, verified identical) vs rounds/stage-3.gltf
via pipeline/render_gltf_png.py. Categories: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3.

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Merged modern church complex footprint 1511.8m2 vs 65x30ft historic church; belfry/cross not legible in candidate render
footprintProblem: merged

### Critique
Nave un-swapped to 30ft-wide x 65ft-deep with gable front and tall arched windows, broken valley reduced. Defining round-arched belfry/cross lost at far end vs stage-3, roof slash remains, tufa stone tan.

### Regression / detail check
Belfry/cross legibility regressed vs stage-3; arches regular, cross not confused with spire where present.
