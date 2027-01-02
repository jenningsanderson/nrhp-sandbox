---
nrhp_ref: '70000481'
name: Somerset Place State Historic Site
state: north-carolina
county: washington
city: Creswell
address: In Pettigrew State Park
gers_id: 0cf0aaca-c288-4ff2-8772-cd4ea34796b1
overture_version: 2
status: held
held_reason: score 22.6 <34; accepted on candidate name 'Collins Mansion' + scale;
  complex mansion only
lon: -76.40492586
lat: 35.78756724
eave_height_m: 8.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000481.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000481.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000481
  substitute_text: https://sah-archipedia.org/buildings/NC-01-187-0035
sculpt: sculpt.py
anchor:
  lon: -76.40492586
  lat: 35.78756724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000a5715e52eb1953c0b891b245d2e441402276018aec1953c0ea9788b7cee441406482d030eb1953c038f35080cde44140588ffb56eb1953c050abe80fcde44140c4d8f802e91953c0a4f732f6cae441403c574a85e71953c0bacb3450cfe4414011a1b6b2e91953c08fd08547d1e441405fb12bd2e91953c09b7e3febd0e44140a5715e52eb1953c0b891b245d2e44140
  bbox:
  - -76.4050622
  - 35.7874439
  - -76.4047559
  - 35.787667
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: score 22.6 <34; accepted on candidate name 'Collins Mansion' + scale;
    complex mansion only
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: 1da322f5-dc01-4fd6-93e5-ade96a44e5e4 F1
  rejudge_agent: 2c4c376b-6c3b-4b53-a257-d0d2d8bc8663 RJ1 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000481 — Somerset Place State Historic Site

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (= candidate, judge fix). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS Text/Photos PDFs are not-digitized placeholders. Substitute text: SAH Archipedia and historic-structures.com nomination extract. 1837-39 2.5-story heart-cypress Greek Revival Collins Mansion, T-plan, main 53x31 ft, rear wing 22x29 ft, five-bay east facade, full-length double porches east and both sides of rear wing, superimposed Doric columns, 6/6 windows, cream-yellow walls, ocher porch, cypress-shake roof, five brick chimneys. No photos viewed; Mapillary not used.

## Match decision

Chosen GERS named 'Collins Mansion' in Overture, score 22.6, dist 17.4 m, area 365.1 m2, margin 7.8 over 'Dairy' (32.4 m2). Score below 34, accepted on exact building name + mansion scale vs small dependencies; identity_held flagged. Rejecting nearest small dependencies by name/size.
Anchor = footprint ring vertex-mean (-76.40492586, 35.78756724), never the NRHP point
(-76.40521531099995, 35.787656827000035).

## Model / stages / palette / heights

Stage1 T-plan massing main+rear wing gables; stage2 five-bay east openings, side/rear doors; stage3 double-deck east porch with superimposed columns/rail, rear-wing side porches, cornice band, five chimneys, steps. Heights inferred from 2.5 stories. Inference: porch column spacing, chimney positions, rear porch simplification.
Heights eave 8.4 m / total 11.0 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

Stage 5 fix (judge J3, 4/4/3/3/2 HELD, largest discrepancy 29 deg rotation):
ANG 90->60.9 deg derived from polygon edges (16.82 m facade edge = 53 ft),
model centred in polygon (porch front v=-11.9, wing end v=9.25 vs polygon
v-12.90..10.29). Rear wing lengthened 7.85->8.8 m (29 ft); documented
double-deck porches flanking the rear wing built (upper decks, superimposed
columns, rails, porch roofs) plus lower east porch rails; five chimneys
moved onto ridges and given brown brick-toned material. Regression vs
stage-3: five-bay rhythm and regular windows unchanged, no new ornament.
Awaiting re-judge; identity still held (score 22.6, named candidate).

## Judge reviews

# Judge review — 70000481 (independent judge J3, tranche-3; not the sculptor)

Scores: 4/4/3/3/2 = 3.2
Verdict: HELD
Largest discrepancy: Model frame is rotated ~29 degrees off the footprint axes (ANG 90 vs footprint edges at 61/151 degrees; footprint span 16.8 m along 61 degrees matches the documented 53 ft facade), so the mansion is not rooted in its polygon despite correct T-plan dimensions.
footprintProblem: wrong-shape

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS Text/Photos in cache-t3-s3 are 22,151-byte not-digitized placeholders; judged against README substitute text (SAH Archipedia/historic-structures extract) and a render of candidate.gltf. No photos viewed.
Massing/roof 4: T-plan main block 16.2x9.5 m plus rear wing and gable roofs match documented 53x31 ft main / 22 ft rear wing; rear wing length 7.85 m is short of 29 ft (8.8 m) and heights are inferred. Openings/bays 4: five-bay east facade both floors, two-bay ends, regular 6/6-scale windows; rear-wing openings partly invented. Features 3: double-deck east porch with superimposed columns and upper rail is the right identity feature, but documented double porches flanking the rear wing are reduced to single decks with columns and no upper deck/rail, and lower east porch has no rail. Materials/color 3: cream-yellow walls and brown cypress-shake roof follow evidence, but porch is generic trim not ocher and five chimneys render near-black (accent) rather than brick. Footprint fit 2: named Collins Mansion candidate (score 22.6, identity held) and area 365 m2 vs modelled plan, but rotation/offset above means corners do not sit in the polygon; six dependencies correctly not modelled, mansion only.
Regression/detail check: windows are regular and aligned, no irregular/overlapping openings; silhouette chimneys (five) present but positions invented and one sits toward the porch roof; no dormers/statue/spire issues. Complexity beyond evidence is limited to chimney/column spacing. Fix first: rotate frame to footprint axis (~61 degrees), re-centre in polygon, then add rear-wing upper porches and brick chimney material.

## Independent re-judge RJ1 (stage-5; did not sculpt/judge/fix)

Final scores: 4/4/3.5/3.5/3 = 3.6
Final verdict: PASS
Verdict: PASS
Largest discrepancy: Identity still held (named candidate, score 22.6 < 34, no photos) and the model sits roughly 1 m inside the polygon on all sides, with rear-wing porches narrower than the polygon's rear block; heights are inferred.
footprintProblem: unsure-match

Critique (massing/openings/features/materials/footprint): Massing 4 — T-plan at documented dimensions (main 16.2x9.5 m, rear wing 6.8 m wide x 8.8 m/29 ft), gable roofs, frame now at 60.9 degrees on the footprint axes; eave/total heights inferred from 2.5 stories. Openings 4 — five-bay east facade both floors, two-bay ends, regular windows; rear-wing openings partly invented. Features 3.5 — double-deck east porch and now double-deck porches flanking the rear wing with superimposed columns and rails; porch roofs are flat slabs and columns lack Doric capitals. Materials 3.5 — cream-yellow walls and brown cypress-shake roof follow evidence, chimneys now brown-toned on the ridges; porch trim is generic, not documented ocher. Footprint 3 — rotation fixed and model centred within the polygon (porch front and wing end inside the v-extents, u within +-8.49 m), but identity remains held and the fit is inset rather than exact; six dependencies correctly not modelled.
Regression vs stage-3: no regression — five-bay rhythm and regular windows unchanged, added rear upper decks/rails and lower east rail are documented features; silhouette chimneys on ridges, no dormers/statue/spire invented. Stage-5 render viewed.
