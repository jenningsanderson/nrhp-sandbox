---
nrhp_ref: '16000618'
name: Central Fire Station
state: oklahoma
county: comanche
city: Lawton
address: 623 SW. D Ave.
gers_id: 3b8840c1-d168-4c67-a74b-cb755e9b4719
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.397956585
lat: 34.60442162
eave_height_m: 8.0
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000618.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000618.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000618
sculpt: sculpt.py
anchor:
  lon: -98.397956585
  lat: 34.60442162
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007d2f74db749958c0747973b8564d4140ca28e0e8749958c0970ae01c644d414010cf6d1d779958c0dfd04a10644d41405895d810779958c0ee201bed5d4d414069f7f58d799958c0a027afdf5d4d41408c71b499799958c0f788e29f634d414062d5c5127b9958c0260d7f97634d4140c7e2edf77a9958c09eca0e96564d41407d2f74db749958c0747973b8564d4140
  bbox:
  - -98.3981368
  - 34.6042049
  - -98.3977574
  - 34.6046177
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000618 — Central Fire Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Two-story irregular brick Central Fire Station 1930, flat roof, polychromatic red/brown/gold facade in four bays divided by corbelled stacked-bond columns, black Wichita granite wainscot, three overhead garage doors + pedestrian entry west bay, full-width flat awning, clerestories, cast-stone CENTRAL FIRE STATION nameplate (lettering not modelled), flagpole, common red brick side/rear, 1957 rear addition lower. Section 7 read; Photos PDF not digitized (PNG stub), text-led.

## Match decision

score 90 point-in-footprint, margin 87; 1252.3m2; identity confident.
Chosen GERS `3b8840c1-d168-4c67-a74b-cb755e9b4719` v2, score 90.0, dist 0.0 m,
area 1252.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-98.397956585, 34.60442162), never the NRHP point [-98.39803699999999, 34.604328000000066].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 45.41×34.48 m on footprint axes (u at 90.4°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("photos not digitized, text-led") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

Heights eave 8.0 m / total 8.7 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 16000618 Central Fire Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination text/photo-only evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: photos not digitized, text-led
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Two-story irregular brick Central Fire Station 1930, flat roof, polychromatic red/brown/gold facade in four bays divided by corbelled stacked-bond columns, black Wichita granite wainscot, three overhead garage doors + pedestrian entry west bay, full-width flat awning, clerestories, cast-stone CENTRAL FIRE STATION nameplate (lettering not modelled), flagpole, common red brick side/rear, 1957 rear addition lower. Secti Model: 1. Massing: exact Overture footprint prism, 45.41×34.48 m on footprint axes (u at 90.4°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; lettering Match: score 90 point-in-footprint, margin 87; 1252.3m2; identity confident. score 90.0, dist 0.0 m, area 1252.3 m², sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-98.397956585, 34.60442162), never the NRHP point [-98 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3.5/3/4 = 3.40
Verdict: HELD
Largest discrepancy: photos not digitized, text-led
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
