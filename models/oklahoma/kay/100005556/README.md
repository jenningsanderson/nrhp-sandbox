---
nrhp_ref: '100005556'
name: Nickles Machine Shop
state: oklahoma
county: kay
city: Ponca City
address: 600 South 1st St.
gers_id: 6dc55ba0-95ad-4e96-b1b8-acf4b5d81231
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 65.3 dist 4.7 area 4124
  polygon-overlap 1.00 whole-block merged/complex; sectional false-front block modelled.
  identity complex/merged flag. NOT DIGITIZED at NPS. Substitute OHS release id=1215:
  Early 20th-Century Commercial industrial Nickles Machine Shop, massive scale entire
  city block, simple distinct sections, false fronts applied brick ornamentation.
  Section heights/openings inferred from type, flagged; not photo-reviewed. Awaiting
  independent judge.'
lon: -97.08442207
lat: 36.6982563
eave_height_m: 7.5
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005556.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005556.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005556
sculpt: sculpt.py
anchor:
  lon: -97.08442207
  lat: 36.6982563
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006e32aa0c634558c0d373c1cf6e594240cf38c3c36a4558c0c7c5072c6f59424034153d4b6b4558c00646031d5259424009afb893634558c012f4bcc0515942406e32aa0c634558c0d373c1cf6e594240
  bbox:
  - -97.0846737
  - 36.6978074
  - -97.0841705
  - 36.6987052
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: score 65.3 dist 4.7 area
    4124 polygon-overlap 1.00 whole-block merged/complex; sectional false-front block
    modelled. identity complex/merged flag. NOT DIGITIZED at NPS. Substitute OHS release
    id=1215: Early 20th-Century Commercial industrial Nickles Machine Shop, massive
    scale entire city block, simple distinct sections, false fronts applied brick
    ornamentation. Section heights/openings inferred from type, flagged; not photo-reviewed.
    Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005556 — Nickles Machine Shop

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1215: Early 20th-Century Commercial industrial Nickles Machine Shop, massive scale entire city block, simple distinct sections, false fronts applied brick ornamentation. Section heights/openings inferred from type, flagged; not photo-reviewed.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `6dc55ba0-95ad-4e96-b1b8-acf4b5d81231` v1, score 65.3, dist 4.7 m,
area 4124.0 m², sources ['OpenStreetMap']. score 65.3 dist 4.7 area 4124 polygon-overlap 1.00 whole-block merged/complex; sectional false-front block modelled. identity complex/merged flag.
Anchor = footprint ring vertex-mean (-97.08442207, 36.69825630), never the NRHP point [-97.08440498402409, 36.69874253597821].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-49.04,49.04] v[-21.03,21.03] m on footprint axes
   (u at 88.3°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.5 m / total 8.6 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): cornice/parapet cap band and raised front parapet; sill band and central arched opening aligned on front face. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100005556 Nickles Machine Shop
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1215: Early 20th-Century Commercial industrial Nickles Machine Shop, massive scale entire city block, simple distinct sections, false fronts applied brick ornamentation. Section heights/openings inferred from type, flagged; not photo-reviewed. Model: 1. Massing: footprint-rooted rect u[-49.04,49.04] v[-21.03,21.03] m on footprint axes (u at 88.3°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 65.3, dist 4.7 m, area 4124.0 m², sources ['OpenStreetMap']. score 65.3 dist 4.7 area 4124 polygon-overlap 1.00 whole-block merged/complex; sectional false-front block modelled. identity complex/merged flag. Anchor = footprint ring vertex-mean (-97.08442207, 36.69825630), never the NRHP point  Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (12 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: merged
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1215: Early 20th-Century Commercial industrial Nickles Machine Shop, massive scale entire city block, simple distinct sections, false fronts applied brick ornamentation. Section heights/openings inferred from type, flagged; not photo-reviewed. Cache: `cache-ok7-1/` (NPS Stage-5 fix components: parapet, arch (evidence-supported: parapet, arch; unsupported/generic: none); triangles 812->854, bbox [45.2, 8.2, 99.5]->[45.2, 8.2, 99.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
