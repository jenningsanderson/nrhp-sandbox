---
nrhp_ref: '82003687'
name: Soldani Mansion
state: oklahoma
county: kay
city: Ponca City
address: 819 E. Central St.
gers_id: 6d437920-713d-4b0f-8787-68608292729a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.07387811
lat: 36.70271704
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003687
sculpt: sculpt.py
anchor:
  lon: -97.07387811
  lat: 36.70271704
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000041c8c38cba4458c09426ef2df6594240edc33016bc4458c0f35c3a41f6594240829a1029bc4458c019cffb5af2594240464e1542bd4458c0fb873e69f25942400aa9914cbd4458c06d1b4641f0594240acebab06bc4458c061e35531f05942402969b40bbc4458c062a1d634ef594240e9297288b84458c092f76008ef5942406690717bb84458c09061bab5f1594240d7625c16b84458c013e4b1b0f1594240dd674b0cb84458c0481f4ebbf35942406c7e575fb84458c030dd7fbff359424090e10c59b84458c0f4be96fcf4594240be45cc91ba4458c023714518f559424041c8c38cba4458c09426ef2df6594240
  bbox:
  - -97.0740539
  - 36.7026072
  - -97.0737334
  - 36.7028276
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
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

# 82003687 — Soldani Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. Soldani Mansion brick beveled plate glass wide eaves green glazed tile roof Mediterranean porches/chimneys broad eaves tall Palladian windows east/stair music/dining rooms service porch; photo 2-story light stucco/brick low tile roof wraparound porch chimneys.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `6d437920-713d-4b0f-8787-68608292729a` v4, score 39.3, dist 0.7 m,
area 491.4 m², sources ['Microsoft ML Buildings']. score 39.3 dist 0.7 area 491; accepted.
Anchor = footprint ring vertex-mean (-97.07387811, 36.70271704), never the NRHP point [-97.07393153399994, 36.70260469800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.44,12.8] v[-11.82,11.94] m on footprint axes
   (u at -1.8°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.4 m / total 10.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003687 Soldani Mansion
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Soldani Mansion brick beveled plate glass wide eaves green glazed tile roof Mediterranean porches/chimneys broad eaves tall Palladian windows east/stair music/dining rooms service porch; photo 2-story light stucco/brick low tile roof wraparound porch chimneys. Model: 1. Massing: footprint-rooted rect u[-15.44,12.8] v[-11.82,11.94] m on footprint axes (u at -1.8°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 39.3, dist 0.7 m, area 491.4 m², sources ['Microsoft ML Buildings']. score 39.3 dist 0.7 area 491; accepted. Anchor = footprint ring vertex-mean (-97.07387811, 36.70271704), never the NRHP point [-97.07393153399994, 36.70260469800007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. Soldani Mansion brick beveled plate glass wide eaves green glazed tile roof Mediterranean porches/chimneys broad eaves tall Palladian windows east/stair music/dining rooms service porch; photo 2-story light stucco/brick low tile roof wraparound porch chimneys. Stage-5 fix components: porch_gable, arches, pilaster, transom_sill (evidence-supported: porch_gable, arches; unsupported/generic: pilaster, transom_sill); triangles 972->1062, bbox [27.0, 11.2, 23.2]->[27.7, 11.2, 24.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
