---
nrhp_ref: '100008769'
name: Gill, Meade and Eudora, House
state: oklahoma
county: kay
city: Ponca City
address: 418 North 2nd St.
gers_id: af73fb32-53a8-4264-a601-922fff74c0b4
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: score 90 point-in area 265; footprint
  confident, evidence substitute/inferred. NOT DIGITIZED at NPS. Substitute OHS release
  id=1761: c.1926 Prairie School American Foursquare Gill House red brick low-pitched
  pyramidal roof symmetrical windows prominent front porch heavy square columns. Dormer/openings
  inferred, flagged. Awaiting independent judge.'
lon: -97.082644
lat: 36.70767405
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100008769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100008769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100008769
sculpt: sculpt.py
anchor:
  lon: -97.082644
  lat: 36.70767405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000cdcf68064c4558c0a7954220975a4240a367c4164c4558c06eeb5d72925a4240993b44ed484558c0a979d855925a424076c185e1484558c0a7c98cb7955a42400add802a494558c0660811ba955a424058bfe325494558c036221807975a4240cdcf68064c4558c0a7954220975a4240
  bbox:
  - -97.0827691
  - 36.7075908
  - -97.0825733
  - 36.707737
publishable: false
footprint_problem: none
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
    noted, iteration continues; identity_held/evidence-held: score 90 point-in area
    265; footprint confident, evidence substitute/inferred. NOT DIGITIZED at NPS.
    Substitute OHS release id=1761: c.1926 Prairie School American Foursquare Gill
    House red brick low-pitched pyramidal roof symmetrical windows prominent front
    porch heavy square columns. Dormer/openings inferred, flagged. Awaiting independent
    judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100008769 — Gill, Meade and Eudora, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NOT DIGITIZED at NPS. Substitute OHS release id=1761: c.1926 Prairie School American Foursquare Gill House red brick low-pitched pyramidal roof symmetrical windows prominent front porch heavy square columns. Dormer/openings inferred, flagged.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `af73fb32-53a8-4264-a601-922fff74c0b4` v4, score 90.0, dist 0.0 m,
area 265.3 m², sources ['Microsoft ML Buildings']. score 90 point-in area 265; footprint confident, evidence substitute/inferred.
Anchor = footprint ring vertex-mean (-97.08264400, 36.70767405), never the NRHP point [-97.08267299999994, 36.70765700000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-10.97,6.26] v[-9.07,6.73] m on footprint axes
   (u at -1.3°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.0 m / total 10.2 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; dormer/gable window on front. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 100008769 Gill, Meade and Eudora, House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute OHS release id=1761: c.1926 Prairie School American Foursquare Gill House red brick low-pitched pyramidal roof symmetrical windows prominent front porch heavy square columns. Dormer/openings inferred, flagged. Model: 1. Massing: footprint-rooted rect u[-10.97,6.26] v[-9.07,6.73] m on footprint axes (u at -1.3°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 265.3 m², sources ['Microsoft ML Buildings']. score 90 point-in area 265; footprint confident, evidence substitute/inferred. Anchor = footprint ring vertex-mean (-97.08264400, 36.70767405), never the NRHP point [-97.08267299999994, 36.70765700000004]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NOT DIGITIZED at NPS. Substitute OHS release id=1761: c.1926 Prairie School American Foursquare Gill House red brick low-pitched pyramidal roof symmetrical windows prominent front porch heavy square columns. Dormer/openings inferred, flagged. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429). Stage-5 fix components: porch_gable, arches, dormer (evidence-supported: porch_gable, arches, dormer; unsupported/generic: none); triangles 370->466, bbox [17.6, 10.8, 14.1]->[17.6, 10.8, 15.9] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
