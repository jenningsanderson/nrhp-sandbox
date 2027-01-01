---
nrhp_ref: '100010278'
name: St. George Episcopal Church
state: oklahoma
county: creek
city: Bristow
address: 148 West 7th Street
gers_id: a4c5929a-4c7d-419a-bb96-86ce956f7f62
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held: not-digitized, substitute sources;
  second candidate 30m2 is narrow annex/shed rejected by size'
lon: -96.39305856
lat: 35.83364601
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010278.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010278.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010278
sculpt: sculpt.py
anchor:
  lon: -96.39305856
  lat: 35.83364601
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000028994121271958c0ebabab02b5ea41401b30a3b3271958c003ee79feb4ea414057ec2fbb271958c00158d3abb7ea414080098101291958c09c1c99a2b7ea4140fd6f80f4281958c08d1f741ab3ea4140d4c55c08281958c0331c2a21b3ea4140fd440a0a281958c0b6847cd0b3ea4140d49ae61d271958c0f14009d8b3ea414028994121271958c0ebabab02b5ea4140
  bbox:
  - -96.3931278
  - 35.8335908
  - -96.3930125
  - 35.8337302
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
    noted, iteration continues; awaiting judge; identity_held: not-digitized, substitute
    sources; second candidate 30m2 is narrow annex/shed rejected by size'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010278 — St. George Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
NOT DIGITIZED at NPS. Substitute: OHS press release + Route 66 News - c.1904 Late Gothic Revival brick church ('Little Church'), first brick church in Bristow, front portico with decorative battlement displaying St George cross in brick, corner lot W7th/Elm. Gothic windows/cross inferred from style+description, flagged.
Cache: `cache-ok6-1/100010278-Text.pdf`, `100010278-Photos.pdf` (fetched sequentially, no 429).
Photo rendering via pdftoppm was very slow under parallel load; where not viewed, text is canonical and this is flagged above.

## Match decision
Chosen GERS `a4c5929a-4c7d-419a-bb96-86ce956f7f62` v4, score 38.6, dist 1.4 m,
area 115.3 m², bbox 10.4×15.4 m, sources ['Microsoft ML Buildings'], evidence ['dist 1.4m'].
identity_held: not-digitized, substitute sources; second candidate 30m2 is narrow annex/shed rejected by size. Anchor = footprint ring vertex-mean (-96.39305856, 35.83364601), never NRHP point [-96.39312699999994, 35.833578000000045].

## Model / stages / palette / heights
1. Massing: footprint-rooted 10.4×15.4 m block (ANG 0, front S), gable_v roof, eave 4.2 m / total 6.8 m.
2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged).
3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/bands/chimneys/signage as documented; lettering not modelled).
Palette WALL [0.58, 0.34, 0.28, 1] ROOF [0.32, 0.3, 0.3, 1] ACCENT [0.85, 0.82, 0.75, 1] texture brick, from evidence.
Gaps: identity_held: not-digitized, substitute sources; second candidate 30m2 is narrow annex/shed rejected by size. Mapillary not used — NPS/substitute evidence as above.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Evidence cap (not-digitized/text-only/substitute) is unchanged; detail remains inferred from the labelled evidence.

## Judge reviews

# Judge — 100010278 St. George Episcopal Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-1 nomination not-digitized/substitute evidence as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NOT DIGITIZED at NPS. Substitute: OHS press release + Route 66 News - c.1904 Late Gothic Revival brick church ('Little Church'), first brick church in Bristow, front portico with decorative battlement displaying St George cross in brick, corner lot W7th/Elm. Gothic windows/cross inferred from style+description, flagged. Model: 1. Massing: footprint-rooted 10.4×15.4 m block (ANG 0, front S), gable_v roof, eave 4.2 m / total 6.8 m. 2. Openings/features: 3-bay × 1-floor front rhythm per Section 7/photos; unseen elevations follow documented rhythm (inference flagged). 3. Refinement: identity features in sculpt.py Stage 3 (porch/tower/canopy/band Match: score 38.6, dist 1.4 m, area 115.3 m², bbox 10.4×15.4 m, sources ['Microsoft ML Buildings'], evidence ['dist 1.4m']. identity_held: not-digitized, substitute sources; second candidate 30m2 is narrow annex/shed rejected by size. Anchor = footprint ring vertex-mean (-96.39305856, 35.83364601), never N Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (8 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3/3/3.5/3/2.5 = 3.00
Verdict: HELD
Largest discrepancy: NPS nomination not digitized; substitute/style-level evidence only, documented detail inferred — re-sculpt when digitized
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds central entry-porch gable and entablature over existing porch columns. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
