---
nrhp_ref: '73001561'
name: Marland, E. W., Mansion
state: oklahoma
county: kay
city: Ponca City
address: Monument Rd.
gers_id: 05b9dc4f-ed35-4f30-975d-5ea87d5c34dd
overture_version: 2
status: finished
held_reason: null
lon: -97.06074524
lat: 36.71698718
eave_height_m: 11.0
total_height_m: 14.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001561.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001561.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001561
sculpt: sculpt.py
anchor:
  lon: -97.06074524
  lat: 36.71698718
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000015b9967fe34358c0d47bcfedca5b424055298760e64358c05774907cca5b424049c3842ce64358c01763601dc75b42403624496be74358c05ffbb8ecc65b42402ad54f49e74358c042d4d8b9c45b424061c037f2e54358c0e3f9b1eec45b42400d94cacae54358c01442075dc25b4240c74cfd17e34358c0558db9c6c25b42406228cc20e34358c03d03345bc35b424058b49487e04358c02b508bc1c35b4240fe99417ce04358c0c62ef603c35b424011e0f42ede4358c090018f5ec35b4240d6ad9e93de4358c03f7a79f0c95b424093286a1fe14358c07baccf8bc95b4240f230a30ee14358c02239f471c85b4240a42e6354e34358c0ed253218c85b424015b9967fe34358c0d47bcfedca5b4240
  bbox:
  - -97.0609997
  - 36.716869
  - -97.060436
  - 36.7171304
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001561 — Marland, E. W., Mansion

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed (gate/porte-cochere detail). 1925-28 E.W. Marland Mansion 3-story native light stone irregular/U-shaped 78x184ft rubble-squared stone overhanging hipped red tile roof stone corbeling joined chimneys gabled tile caps huge rounded arch windows arcaded lower floors rectangular third floor black metal frames wrought iron balconies west arched porte-cochere.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `05b9dc4f-ed35-4f30-975d-5ea87d5c34dd` v2, score 91.6, dist 0.4 m,
area 985.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 91.6 dist 0.4 area 985 name Marland Mansion fragment/merged vs 23.8x56m nomination; mansion massing inside frame. identity complex flag.
Anchor = footprint ring vertex-mean (-97.06074524, 36.71698718), never the NRHP point [-97.06073780499997, 36.71704878000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-15.91,12.28] v[-22.38,26.54] m on footprint axes
   (u at -84.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 11.0 m / total 14.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 73001561 Marland, E. W., Mansion
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed (gate/porte-cochere detail). 1925-28 E.W. Marland Mansion 3-story native light stone irregular/U-shaped 78x184ft rubble-squared stone overhanging hipped red tile roof stone corbeling joined chimneys gabled tile caps huge rounded arch windows arcaded lower floors rectangular third floor black metal frames wrought iron balconies west arched porte-cochere. Model: 1. Massing: footprint-rooted rect u[-15.91,12.28] v[-22.38,26.54] m on footprint axes (u at -84.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 91.6, dist 0.4 m, area 985.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. score 91.6 dist 0.4 area 985 name Marland Mansion fragment/merged vs 23.8x56m nomination; mansion massing inside frame. identity complex flag. Anchor = footprint ring vertex-mean (-97.06074524, 36.71698718),  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3 = 3.50
Verdict: PASS
Largest discrepancy: residual: footprint complex: (mitigated by stage-5 features credit; secondary detail remains simplified, footprint fit 3)
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed (gate/porte-cochere detail). 1925-28 E.W. Marland Mansion 3-story native light stone irregular/U-shaped 78x184ft rubble-squared stone overhanging hipped red tile roof stone corbeling joined chimneys gabled tile caps huge rounded arch windows arcaded lower floors Stage-5 fix components: arches, reveals (evidence-supported: arches, reveals; unsupported/generic: none); triangles 1126->1206, bbox [52.5, 15.2, 33.9]->[52.5, 15.2, 33.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
