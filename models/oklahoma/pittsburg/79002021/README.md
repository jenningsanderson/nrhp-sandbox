---
nrhp_ref: '79002021'
name: Busby Office Building
state: oklahoma
county: pittsburg
city: McAlester
address: 113 E. Carl Albert Pkwy.
gers_id: 61b2a27b-2fba-4367-812c-7778bac086d8
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held: nearest annex-named 763.9m2 rejected (Pittsburg
  County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3,
  20.9x7.3m narrow deep plan fits 3-bay office front. identity_held. Awaiting independent
  judge.'
lon: -95.76755173
lat: 34.93311475
eave_height_m: 9.5
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002021.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002021.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002021
sculpt: sculpt.py
anchor:
  lon: -95.76755173
  lat: 34.93311475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000043f9275d1ff157c00ad5720c6d77414032a8db7e1ef157c078d4981073774140252598c51ff157c042d5438f737741406c1679a320f157c0d4d51d8b6d77414043f9275d1ff157c00ad5720c6d774140
  bbox:
  - -95.7676171
  - 34.9330154
  - -95.7674863
  - 34.9332141
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held: nearest annex-named 763.9m2 rejected
    (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m
    area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held.
    Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002021 — Busby Office Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1907 Busby Office Building: dark brick, two pilasters flanking front, ground floor four windows + door (photo: storefront glazing + side door), covered clerestory metal strip, white stone string course, upper three Renaissance windows with stone lintels, decorative white stone cornice with leaf molding, date 1907 divided by large decorative crest, white stone crown; photo front viewed.

## Match decision

Chosen GERS `61b2a27b-2fba-4367-812c-7778bac086d8` v1, score 24.9, dist 15.1 m,
area 152.3 m², sources ['OpenStreetMap']. nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held.
Anchor = footprint ring vertex-mean (-95.76755173, 34.93311475), never the NRHP point [-95.76772364499999, 34.93324956500004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.44,10.44] v[-3.65,3.65] m on footprint axes
   (u at 76.6°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.
5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep pla") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

Heights eave 9.5 m / total 10.4 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason and match decision;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient except where evidence note says photos not digitized.

## Judge reviews

# Judge — 79002021 Busby Office Building
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held. Awaiting independent judge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1907 Busby Office Building: dark brick, two pilasters flanking front, ground floor four windows + door (photo: storefront glazing + side door), covered clerestory metal strip, white stone string course, upper three Renaissance windows with stone lintels, decorative white stone cornice with leaf molding, date 1907 divided by large decorative crest, white stone crown; photo front viewed. Model: 1. Massing: footprint-rooted rect u[-10.44,10.44] v[-3.65,3.65] m on footprint axes (u at 76.6°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 24.9, dist 15.1 m, area 152.3 m², sources ['OpenStreetMap']. nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held. Anchor = footprint ring vertex-mean  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest annex-named 763.9m2 rejected (Pittsburg County Courthouse Annex, wrong name/size); chosen 61b2a27b dist 15.1m area 152.3, 20.9x7.3m narrow deep plan fits 3-bay office front. identity_held. Awaiting independent judge.
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
