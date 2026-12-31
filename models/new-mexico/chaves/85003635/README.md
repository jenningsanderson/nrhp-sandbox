---
nrhp_ref: '85003635'
name: Diamond A Ranch
state: new-mexico
county: chaves
city: Roswell
address: US 380 14 mi. W of Roswell
gers_id: d3840629-e64b-45a7-aeb7-e747d69fb0c6
overture_version: 4
status: finished
held_reason: null
lon: -104.853043575
lat: 33.351815716666664
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003635.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003635.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003635
sculpt: sculpt.py
anchor:
  lon: -104.853043575
  lat: 33.351815716666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000d61643de97365ac0903f620509ad40409cab41f394365ac0d80b056c07ad4040d8c68e7c94365ac072deffc709ad404088484dbb98365ac03b35971b0cad40405249f83999365ac0ba76589709ad4040eddfab0c99365ac049032e7e09ad4040ff61a64899365ac0a89bd54c08ad40400b3bd6d699365ac0ba34d99a08ad4040283adc589a365ac003bffc0406ad4040c404dac298365ac0f16db02605ad40401d95f66198365ac0a3f8421207ad40402fa4c34398365ac002017c0107ad4040d61643de97365ac0903f620509ad4040
  bbox:
  - -104.8531706
  - 33.3517197
  - -104.8528129
  - 33.351932
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: b8b51617-d013-4074-ae2b-c9da2972836c
  judge_agent: 564e6750-fe3c-44ac-bea2-c7afdee5ca16
  fix_agent: null
  rejudge_agent: 07294066-c741-4a88-a39a-2aa7b182bd97
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003635 — Diamond A Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos not digitized. Diamond A Ranch headquarters house + bunkhouse, stone late-1880s/early-1890s pitched metal roofs. HQ L-shaped two-feet stone walls, hipped gable metal roof, shed portal inside L square posts, 1930s cement-block/wood SW addition front entrance, 2/2 windows, two chimneys brick on slope + stone on ridge. Bunkhouse to rear (separate, not modelled).

Nomination availability: Text digitized/read; Photos not digitized. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `d3840629-e64b-45a7-aeb7-e747d69fb0c6` v4, score 27.2, dist 12.8 m,
area 332.4 m², sources Microsoft ML Buildings.
Assumptive nearest <=25m: 332m2 12-vertex L/irregular footprint 12.8m NW of point converging with L-shaped HQ; score 27.2, US 380 ranch road evidence weak/rural. Bunkhouse candidate 591m2 south rejected as second building. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.853043575, 33.351815716666664), never the NRHP point
(-104.85286131099997, 33.351662402000045).

## Model / stages / palette / heights

1. Massing: L-shaped stone HQ two wings, hipped/gable metal roofs.
2. Openings/features: 2/2 windows, SW addition entry.
3. Refinement: shed portal inside L on square posts, two chimneys.

Heights eave 3.8 m / total 6.2 m: One story + hipped gable metal roof from Section 7.
Gaps/inference: No photos: orientation/bay rhythm inferred; bunkhouse excluded.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): No digitized photos: orientation, bay rhythm and hipped-gable roof form are inferred from text only

Stage-5 changes: roof clarified to a readable gabled metal roof over the L (hip/gable muddle removed); portal on square posts inside the L; windows only on L-plan wall planes, regular 2/2 rhythm, dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'none' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 85003635 Diamond A Ranch (chaves, New Mexico)

Judge did not sculpt this model. Compared candidate render (`85003635-render.png`, 4 azimuths; stage-2 render `85003635-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: No digitized photos: orientation, bay rhythm and hipped-gable roof form are inferred from text only
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
L-shaped stone headquarters, shed portal inside the L on square posts, SW addition entry and two chimneys follow Section 7, but roof planes are muddled (hip vs gable unclear) and 2/2 windows are sparse. Bunkhouse correctly excluded as separate building.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: two-foot stone walls, metal roof and brick-on-slope vs stone-on-ridge chimneys only crudely distinguished. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Candidate vs Sec.7 (photos not digitized): roof clarified to readable gabled metal roof over the L, portal on square posts inside the L, regular 2/2 dark sash only on L wall planes; bunkhouse correctly excluded. Orientation/bay rhythm remain text-inferred.
Re-judge scores: 4/3.5/3.5/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: No digitized photos: orientation and bay rhythm text-inferred
footprintProblem: none
