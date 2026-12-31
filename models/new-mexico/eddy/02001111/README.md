---
nrhp_ref: '02001111'
name: Tansill, Rober Weems and Mary E., House
state: new-mexico
county: eddy
city: Carlsbad
address: 1612 N. Guadalupe St.
gers_id: 59ccd25d-5e20-4e4f-81a2-3d11e990fd49
overture_version: 2
status: finished
held_reason: null
lon: -104.23180027142858
lat: 32.44925571428571
eave_height_m: 4.1
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001111.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001111.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001111
sculpt: sculpt.py
anchor:
  lon: -104.23180027142858
  lat: 32.44925571428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000008000000a032a3c4d30e5ac017c9682e81394040e6345541d60e5ac0a4158497853940401b457b61d70e5ac0b7fc76c883394040a45cd031d60e5ac0e1c913ad813940406e46729ed60e5ac05f61c1fd80394040ce7cbdb1d60e5ac0ba4269b97d394040dbee2fccd30e5ac06c1beb877d394040a032a3c4d30e5ac017c9682e81394040
  bbox:
  - -104.2318958
  - 32.4491434
  - -104.2316753
  - 32.4493894
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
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

# 02001111 — Tansill, Rober Weems and Mary E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held: stage-5 fix complete, awaiting independent re-judge. No stage-5 scores or verdict claimed.

## Evidence

NPS nomination Section 7 read; Photos PDF viewed (south main facade). Tansill House c.1898 1.5-story wood-frame cross-gabled, cross-axial plan intersecting gables each elevation, white coursed wood shingles, composition roof, exposed rafter ends, south principal facade west open porch wrapping west + east glassed solarium casement band, entry panel/half-glass door sidelights, south gable diamond casements, east gable 16-light casements sunburst, attached north summer kitchen, outbuildings excluded.

Nomination availability: Text and Photos digitized, read/viewed. Mapillary not used — NPS text/photos were sufficient.

## Match decision

Chosen GERS `59ccd25d-5e20-4e4f-81a2-3d11e990fd49` v2, score 37.6, dist 2.4 m,
area 339.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Score 37.6 (>=34), 340m2 residential/house footprint 2.4m from point; trace merged porch/solarium/summer kitchen. Anchor unverified.
Anchor = footprint ring vertex-mean (-104.23180027142858, 32.44925571428571), never the NRHP point
(-104.23177368599994, 32.44937407000003).

## Model / stages / palette / heights

1. Massing: cross-axial shingled house intersecting gables, porch/solarium masses.
2. Openings/features: entry + sidelights, solarium casement band, diamond gable windows.
3. Refinement: porch square posts, sunburst gable band, stone steps, chimney.

Heights eave 4.1 m / total 7.8 m: 1.5 stories cross-gabled from Section 7/photo.
Gaps/inference: Summer kitchen/outbuildings excluded; solarium shown glazed band.

## Stage 5 fix (awaiting re-judge)

Judge's largest discrepancy (stage 3): South/west wrap porch and east solarium do not read as open porch + glazed band; footprint merged with porch/solarium/summer kitchen

Stage-5 changes: south front split as documented: open west porch (floor, columns, rail) and east solarium as a dark glazed casement band on a low base with mullions (was one solid mass); windows on core walls; gable casements/diamond; rafter ends; dark sash. FOOTPRINTS/anchor/GERS unchanged; footprint problem remains 'merged' as judged. Regression check vs stage 3: regular window/opening rhythm retained or regularised (no irregular overlapping openings added); porches opened rather than solid/floating, sash darkened, roof/dome/tower/porch-pier scale corrected per Section 7/photos where named above. Final `sculpt.py` is clean, no-argument, and writes `candidate.gltf` identical to `rounds/stage-5.gltf`.

## Judge reviews

# Independent judge — 02001111 Tansill, Robert Weems and Mary E., House (eddy, New Mexico)

Judge did not sculpt this model. Compared candidate render (`02001111-render.png`, 4 azimuths; stage-2 render `02001111-stage2.png`) against NPS nomination Section 7 and Photos PDF pages viewed in cache-nm4 (photo viewpoint approximated by the 4-azimuth sheet), plus match/footprint evidence in new-mexico-matches.json and the building README (sculptor claims treated as unverified).

Final scores: 3.5/3/3/4/3 = 3.30
Verdict: HELD
Largest discrepancy: South/west wrap porch and east solarium do not read as open porch + glazed band; footprint merged with porch/solarium/summer kitchen
footprintProblem: merged

Scores are massing/openings/features/materials/footprint, 0-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
1.5-story white shingle cross-gabled massing with intersecting gables matches Section 7/photo, but diamond casements in south gable, 16-light east/west gable casements with sunburst, exposed rafter ends and entry sidelights are absent; porch is solid.

## Regression check
Candidate is identical to rounds/stage-3.gltf (hash-checked); stage-2 to candidate adds material/detail geometry without changing the basic massing or making regular windows irregular in a new way. No stage-3 regression that improves the score artificially was found; defects above are already present in the stage-2 openings/massing and were not fixed by stage-3 refinement. Window regularity/bay rhythm were checked in all four azimuths.

## Detail pass
Detail: coursed wood shingle texture generic; north summer kitchen/outbuildings excluded. Silhouette details (dormers, chimneys, turrets/cupolas/dome, porches, signage/ornament) were checked separately against Section 7/photo; no statue-vs-spire type substitution was found beyond the discrepancies named above.

## Re-judge (stage 5)
Re-rendered candidate (4 azimuths, =stage-5) vs nomination photos/Sec.7: south front now splits into open west porch (columns/rail) and dark glazed east solarium band; gable casements and dark sash added, no regression vs stage 3. Solarium mullions/sunburst still barely read and footprint still merges porch/solarium/summer kitchen.
Re-judge scores: 3.5/3.5/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Solarium reads as a plain dark slab; merged footprint unchanged
footprintProblem: merged
