---
nrhp_ref: '85000567'
name: Methodist Episcopal Church, South
state: oklahoma
county: comanche
city: Lawton
address: 702 D Ave.
gers_id: 272bb1f7-4a3e-49d9-953f-2d5a4df5451c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.39890257727274
lat: 34.603700059090905
eave_height_m: 9.2
total_height_m: 11.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000567
sculpt: sculpt.py
anchor:
  lon: -98.39890257727274
  lat: 34.603700059090905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000017000000e00b38f08f9958c01fd37f7b434d4140d5c5127b8d9958c0313e71a5434d41406452e8618d9958c08c39beac3f4d414079799510879958c02183cb19404d41405011f120879958c02bf702b3424d414015cec9e6859958c0b4acfbc7424d414021d8a7d2859958c08c39beac3f4d414065d9dd4d819958c09ed2c1fa3f4d414065f0e65f819958c0372ff3c2424d4140824b112a829958c0ea3587b5424d41400b181351829958c04021f1e1484d41409415c3d5819958c0109d54ea484d41408e10d4df819958c00a922d814a4d41403a26e6b4829958c027d9ea724a4d4140ab8207bc829958c003cfbd874b4d4140698aa5ed849958c0d921fe614b4d4140aa4b21eb849958c0e6cfb7054b4d4140465046a68d9958c0d4da8f6f4a4d41403b2f5fa88d9958c0c82cd6cb4a4d414058fdb6cc8e9958c069f68ab84a4d4140160e29ab8e9958c0f4d7d072454d41400486f6fb8f9958c042a32a5c454d4140e00b38f08f9958c01fd37f7b434d4140
  bbox:
  - -98.3994131
  - 34.6035057
  - -98.3985171
  - 34.6038675
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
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

# 85000567 — Methodist Episcopal Church, South

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Methodist Episcopal Church South / Centenary 1922-24 Greek Revival buff brick, half-basement+two stories, monumental two-story Ionic portico, pediment dentils+wheel window raised keystones, broad 12-step entrance, T plan broad north front, low-pitched composition roof two chimneys, masonry gable parapets limestone coping round windows, limestone cornice/architrave, three entry doors pilasters, two-story stained sanctuary windows between pilasters, later two-story classroom addition. Section 7 read; Photos viewed.

## Match decision

score 34.1 at 5.9m, 2535.1m2 T-plan+addition merged, margin 28.9 over First Christian footprint across street (rejected, that is 85000566); identity confident-ish, complex flag.
Chosen GERS `272bb1f7-4a3e-49d9-953f-2d5a4df5451c` v4, score 34.1, dist 5.9 m,
area 2535.1 m², sources ['Microsoft ML Buildings'], evidence ['dist 5.9m'].
Anchor = footprint ring vertex-mean (-98.39890257727274, 34.603700059090905), never the NRHP point [-98.39875135999995, 34.60391483300003].

## Model / stages / palette / heights

1. Massing: exact Overture footprint prism, 81.3×39.27 m on footprint axes (u at -177.7°,
   front at +v), documented roof form.
2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos.
3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs
   as documented; lettering not modelled.
5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("T-plan+addition merged; monumental Ionic portico/pediment weak on front bbox face") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

Heights eave 9.2 m / total 11.8 m from nomination form, story count and photo
proportion. Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or text-led where
labelled) were the evidence base.

## Judge reviews

# Judge — 85000567 Methodist Episcopal Church, South
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: T-plan+addition merged; monumental Ionic portico/pediment weak on front bbox face
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Methodist Episcopal Church South / Centenary 1922-24 Greek Revival buff brick, half-basement+two stories, monumental two-story Ionic portico, pediment dentils+wheel window raised keystones, broad 12-step entrance, T plan broad north front, low-pitched composition roof two chimneys, masonry gable parapets limestone coping round windows, limestone cornice/architrave, three entry doors pilasters, two-story stained sanct Model: 1. Massing: exact Overture footprint prism, 81.3×39.27 m on footprint axes (u at -177.7°, front at +v), documented roof form. 2. Openings/features: documented bay rhythm, doors and windows per Section 7/photos. 3. Refinement: identity features, bands/cornices, chimneys, porch/portico/tower/signs as documented; letterin Match: score 34.1 at 5.9m, 2535.1m2 T-plan+addition merged, margin 28.9 over First Christian footprint across street (rejected, that is 85000566); identity confident-ish, complex flag. score 34.1, dist 5.9 m, area 2535.1 m², sources ['Microsoft ML Buildings'], evidence ['dist 5.9m']. Anchor = footprint rin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: T-plan+addition merged; monumental Ionic portico/pediment weak on front bbox face
footprintProblem: merged
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; cornice/parapet cap band with dentil/bracket course and raised front parapet; vertical reveal strips and string course separating merged/addition masses on the front. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
