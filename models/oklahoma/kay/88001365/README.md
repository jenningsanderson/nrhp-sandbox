---
nrhp_ref: '88001365'
name: Newkirk Water Purification Plant
state: oklahoma
county: kay
city: Newkirk
address: Tenth and Elm Sts.
gers_id: 6bf5ecdd-30fb-4d2f-95e8-835e963c163a
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held complex/merged:
  nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect
  subset. NPS Text+Photos digitized; WPA TR text sparse for individual building, photos
  viewed: tall narrow water purification plant tower/block external stair/chute basin
  wall small white building water tower behind (tower structure not modelled as building).
  Form primarily photo-based, flagged. Awaiting independent judge.'
lon: -97.0512554
lat: 36.87865001
eave_height_m: 9.5
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001365
sculpt: sculpt.py
anchor:
  lon: -97.0512554
  lat: 36.87865001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c91b052d494358c0bf524c9473704240c91b052d494358c054466d2c72704240667ca9e9444358c0c086962b727042409b1c3ee9444358c0a87b53477d70424047fe0527474358c03d3b2a487d70424047fe0527474358c0082ea0617b704240da2736d5494358c09ded76627b704240a587a1d5494358c0bf524c9473704240c91b052d494358c0bf524c9473704240
  bbox:
  - -97.0513815
  - 36.8784842
  - -97.051081
  - 36.8788233
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.5, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held complex/merged:
    nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside
    rect subset. NPS Text+Photos digitized; WPA TR text sparse for individual building,
    photos viewed: tall narrow water purification plant tower/block external stair/chute
    basin wall small white building water tower behind (tower structure not modelled
    as building). Form primarily photo-based, flagged. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001365 — Newkirk Water Purification Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white building water tower behind (tower structure not modelled as building). Form primarily photo-based, flagged.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `6bf5ecdd-30fb-4d2f-95e8-835e963c163a` v4, score 30.4, dist 9.6 m,
area 892.1 m², sources ['Microsoft ML Buildings']. identity_held complex/merged: nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect subset.
Anchor = footprint ring vertex-mean (-97.05125540, 36.87865001), never the NRHP point [-97.05134789699997, 36.878852008000024].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-18.33,19.16] v[-15.53,11.23] m on footprint axes
   (u at 90.0°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 9.5 m / total 11.5 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; vertical reveal strips and string course separating merged/addition masses on the front; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held complex/merged: nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect subset. NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 88001365 Newkirk Water Purification Plant
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex/merged: nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect subset. NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white 
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white building water tower behind (tower structure not modelled as building). Form primarily photo-based, flagged. Model: 1. Massing: footprint-rooted rect u[-18.33,19.16] v[-15.53,11.23] m on footprint axes (u at 90.0°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 30.4, dist 9.6 m, area 892.1 m², sources ['Microsoft ML Buildings']. identity_held complex/merged: nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect subset. Anchor = footprint ring vertex-mean (-97.05125540, 36.87865001), never the NRHP point [-97.0513478969999 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/4/3.5/3.5/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held complex/merged: nearest score 30.4 dist 9.6 area 892 incl basins; plant block modelled inside rect subset. NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized; WPA TR text sparse for individual building, photos viewed: tall narrow water purification plant tower/block external stair/chute basin wall small white building water tower behind (tower structure not modelled as building). Form primarily photo-based, flagged. Cache: `cache-ok7-1/` (NPS PDFs Stage-5 fix components: tower, arch, reveals, pilaster (evidence-supported: tower, arch, reveals; unsupported/generic: pilaster); triangles 552->642, bbox [24.7, 10.9, 34.6]->[24.7, 11.5, 37.6] m. Credit given only for: massing, openings. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
