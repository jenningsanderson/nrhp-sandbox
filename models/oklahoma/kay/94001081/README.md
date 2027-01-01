---
nrhp_ref: '94001081'
name: First Presbyterian Church of Tonkawa
state: oklahoma
county: kay
city: Tonkawa
address: 109 S. 4th St.
gers_id: 13b4e94b-0bcd-43d8-babc-35f21a16008d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.30544377
lat: 36.6787508
eave_height_m: 6.2
total_height_m: 10.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001081
sculpt: sculpt.py
anchor:
  lon: -97.30544377
  lat: 36.6787508
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000e08101848f5358c03f6c8e18e2564240348694fa8d5358c057ae5c14e2564240db824a018e5358c0e9f6ed7fdb564240245289a18b5358c042fa3779db564240a7d4809c8b5358c0d45fafb0e0564240cbf5b6998a5358c016212baee0564240a17609988a5358c0bce9961de25642406c63473e8a5358c0272ac01ce256424084a5153a8a5358c0efa83121e6564240c2233b808f5358c0d261742fe6564240e08101848f5358c03f6c8e18e2564240
  bbox:
  - -97.3056345
  - 36.6785728
  - -97.3053117
  - 36.6788997
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001081 — First Presbyterian Church of Tonkawa

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. First Presbyterian Tonkawa one-story vernacular side-steeple Late Gothic Revival weatherboard white limestone foundation asphalt cross-gabled roof slight overhang arched stained windows fanlights bell tower south enclosed pyramidal roof balustrade rear addition ramp/porch.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `13b4e94b-0bcd-43d8-babc-35f21a16008d` v4, score 90.0, dist 0.0 m,
area 708.4 m², sources ['Microsoft ML Buildings']. score 90 point-in area 708 incl additions; confident with complex flag.
Anchor = footprint ring vertex-mean (-97.30544377, 36.67875080), never the NRHP point [-97.30539788099998, 36.678676600000074].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-17.05,11.68] v[-19.65,16.35] m on footprint axes
   (u at -0.4°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 6.2 m / total 10.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex:") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 94001081 First Presbyterian Church of Tonkawa
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. First Presbyterian Tonkawa one-story vernacular side-steeple Late Gothic Revival weatherboard white limestone foundation asphalt cross-gabled roof slight overhang arched stained windows fanlights bell tower south enclosed pyramidal roof balustrade rear addition ramp/porch. Model: 1. Massing: footprint-rooted rect u[-17.05,11.68] v[-19.65,16.35] m on footprint axes (u at -0.4°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 708.4 m², sources ['Microsoft ML Buildings']. score 90 point-in area 708 incl additions; confident with complex flag. Anchor = footprint ring vertex-mean (-97.30544377, 36.67875080), never the NRHP point [-97.30539788099998, 36.678676600000074]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (11 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex:
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. First Presbyterian Tonkawa one-story vernacular side-steeple Late Gothic Revival weatherboard white limestone foundation asphalt cross-gabled roof slight overhang arched stained windows fanlights bell tower south enclosed pyramidal roof balustrade rear addition Stage-5 fix components: tower, porch_gable, arches, reveals (evidence-supported: tower, porch_gable, arches, reveals; unsupported/generic: none); triangles 502->628, bbox [30.2, 15.5, 36.3]->[30.2, 15.5, 38.4] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
