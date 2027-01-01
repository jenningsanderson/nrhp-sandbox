---
nrhp_ref: '84003074'
name: Mahoney House and Garage
state: oklahoma
county: kay
city: Tonkawa
address: 302 N. Main Ave.
gers_id: 61c0e26f-9649-477a-924c-f40a4a525c19
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.30945981
lat: 36.68135935
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003074
sculpt: sculpt.py
anchor:
  lon: -97.30945981
  lat: 36.68135935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bae875d5cd5358c0422a2048395742401211fe45d05358c0e321e7583957424095aafe52d05358c04ae5924f3457424067ea1ad2cd5358c0aaedcb3e345742403d6b6dd0cd5358c0741c89e134574240a96917d3cc5358c0cd1fd3da34574240af6e06c9cc5358c0cbf9bda838574240e46723d7cd5358c072f673af38574240bae875d5cd5358c0422a204839574240
  bbox:
  - -97.3095901
  - 36.6812819
  - -97.3093741
  - 36.6814376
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

# 84003074 — Mahoney House and Garage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. Mahoney House square 2-story brick running bond cross-hipped roof attenuated rafters ashlar surrounds 3 chimneys red tile caps west arcaded porch double arches carved columns gabled porch entry 8/8 sash second balconies Palladian north porte-cochere elliptical brick embattlements pilasters tile caps; garage separate not modelled.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `61c0e26f-9649-477a-924c-f40a4a525c19` v4, score 90.0, dist 0.0 m,
area 300.3 m², sources ['Microsoft ML Buildings']. score 90 point-in area 300; confident, garage excluded.
Anchor = footprint ring vertex-mean (-97.30945981, 36.68135935), never the NRHP point [-97.30947986099994, 36.68134859300005].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-8.53,8.46] v[-7.55,11.49] m on footprint axes
   (u at 89.1°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.6 m / total 10.4 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003074 Mahoney House and Garage
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Mahoney House square 2-story brick running bond cross-hipped roof attenuated rafters ashlar surrounds 3 chimneys red tile caps west arcaded porch double arches carved columns gabled porch entry 8/8 sash second balconies Palladian north porte-cochere elliptical brick embattlements pilasters tile caps; garage separate not modelled. Model: 1. Massing: footprint-rooted rect u[-8.53,8.46] v[-7.55,11.49] m on footprint axes (u at 89.1°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 300.3 m², sources ['Microsoft ML Buildings']. score 90 point-in area 300; confident, garage excluded. Anchor = footprint ring vertex-mean (-97.30945981, 36.68135935), never the NRHP point [-97.30947986099994, 36.68134859300005]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. Mahoney House square 2-story brick running bond cross-hipped roof attenuated rafters ashlar surrounds 3 chimneys red tile caps west arcaded porch double arches carved columns gabled porch entry 8/8 sash second balconies Palladian north porte-cochere elliptical Stage-5 fix components: porch_gable, service, arches, pilaster (evidence-supported: porch_gable, service, arches, pilaster; unsupported/generic: none); triangles 692->812, bbox [19.4, 11.4, 15.8]->[21.5, 11.4, 16.2] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
