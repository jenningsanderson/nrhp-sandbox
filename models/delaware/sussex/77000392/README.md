---
nrhp_ref: '77000392'
name: Coleman House
state: delaware
county: sussex
city: Lewes
address: 422 Kings Hwy.
gers_id: 294ec31d-73cb-4e6a-8670-67611e0359c7
overture_version: 4
status: held
lon: -75.1414274375
lat: 38.77026325
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000392.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000392.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000392
anchor:
  lon: -75.1414274375
  lat: 38.77026325
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c92bc6af0ec952c0e0fda7d19a6243406f0ed76a0fc952c064ce8eaf98624340234c512e0dc952c02abc15d39662434064ae0caa0dc952c00171b268956243408385387b0cc952c096ee096d94624340124658f90ac952c0d03ccad2986243404784903d0cc952c00536e7e099624340051f39880cc952c047e3f50599624340c92bc6af0ec952c0e0fda7d19a624340
  bbox:
  - -75.141566
  - 38.7701546
  - -75.1412948
  - 38.7703497
footprint_problem: unsure-match
publishable: false
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive: margin 1.2 over adjacent-house candidate'
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity assumptive: margin 1.2 over adjacent-house
    candidate'
  sculptor_agent: 8db8abf3-b3b5-440b-8cc6-2090272ab8c6
  judge_agent: 7dcc6106-2f7d-469f-ac42-57a23520434b
  fix_agent: 1ee56f44-cd07-492d-a8b8-4b7bc39359dd
  rejudge_agent: 0e5a946a-9238-49fc-b99a-e350cde20d4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000392 — Coleman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7 p.3; Photos pp.1-12 (exterior pp.1,3,5,7,9,11). Form: Red cypress-shingle 3-bay 2-storey main (south) + 1.5-storey wing (north, 2 gabled dormers/side) in line on east facade, 20c kitchen wing west, screened porch east, two interior chimneys, box cornices, batten shutters.
Full quoted specifics are in the `sculpt.py` docstring. No Mapillary used
(NPS photos sufficient for principal elevations; unseen elevations follow
documented bay rhythm and are labelled inference there).

## Match decision

Chosen 294ec31d-73cb-4e6a-8670-67611e0359c7 v4, score 37.2, dist 2.8 m, area 230.2 m2. REJECTED eb6776be (36.0, 4.0 m, 299.2 m2) only by score margin 1.2 and plan fit (chosen T-plan = east main/wing strip + west kitchen protrusion per Section 7); adjacent-house confusion remains possible - identity assumptive/provisional, anchor unverified.
Anchor = footprint ring vertex-mean (-75.1414274375, 38.77026325), never the NRHP point
[-75.14144291899999, 38.77014969600003]. Overture release 2026-12-16.0, sources ['Microsoft ML Buildings'],
name None, height 4.802751064300537.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays, dormers/chimneys/porch/tower
   features per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle), cornices/bands,
   brackets/shutters/awnings as documented.

Heights: eave 5.6 m, total 8.0 m. Eave 5.6/ridge 8.0m from two-storey main proportion in Photos pp.3,11; Overture height 4.80m noted, below main ridge, not used as total.
Uncertainties: oversize/merged-porch possible; identity margin small; see match decision. Status held pending
independent judge (finalize sets finished/held).

## Stage 5 fix round (judge HELD 3.2)
Largest discrepancy (identity margin 1.2 over adjacent candidate
eb6776be) re-verified, not resolvable from cache alone: chosen footprint
UV plan is an east strip (main south + 1.5-storey wing north in line,
7.6 m deep) with a west kitchen-wing protrusion, matching Section 7's
plan exactly, which the larger 299.2 m2 adjacent candidate does not
demonstrate; identity remains assumptive/provisional. Geometry fixes:
east screened porch enclosed with dark screen panels, framing columns,
door gap and railed stoop per Photo p.1 (was slab+posts, 0.8 m deep;
now 1.9 m); batten shutters added to all upper main windows and the wing
east window, ground shutters realigned to bay centres; west kitchen
wing slimmed (eave 3.0->2.7 m, ridge 5.2->4.5 m, inset) as it read
oversized; chimneys wall -> accent (brick, Photos pp.9/11); kitchen
south windows added. Render checked vs Photos pp.1/3.

## Judge reviews

# Judge — 77000392 Coleman House (independent, did not sculpt)

Final scores: 3.5/3.5/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Identity is unproven — chosen footprint beats adjacent-house candidate eb6776be by only 1.2 points, so verify the match (address/plan) before trusting placement.
footprintProblem: unsure-match

- Massing/roof 3.5: 2-storey 3-bay main south + 1.5-storey wing north in line on east facade, west kitchen wing, pitched roofs and two gabled dormers per wing side match Photos pp.3,9,11; west kitchen block reads oversized in render.
- Openings/bays 3.5: Regular 3-bay east main (door centre, windows flanking, 3 above) per photo p.3; batten shutters only on two ground-floor main windows, missing on upper/wing windows shown shuttered.
- Features 3.0: Two interior chimneys, box cornices and door awnings present; east screened porch is only slab, roof and posts — no screen/glazing enclosure as in photo p.1.
- Materials/color 3.5: Red cypress-shingle wall texture/palette and grey shingled roof per Section 7 (render tool ignores wall texture, judged from sculpt palette).
- Footprint fit 2.5: T-plan (east strip + west protrusion) fits Section 7, but 230 m2 footprint may merge porch and identity margin over adjacent house is tiny.
- Identity: Assumptive/provisional — plausible plan fit, not confirmed; anchor unverified.

## Re-Judge (independent, stage-5, did not sculpt or fix)
Re-Judge scores: 3.5/4.0/3.5/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: Identity still unproven — chosen footprint beat adjacent-house candidate eb6776be by only 1.2 points and no new address/plan evidence resolves the match.
footprintProblem: unsure-match

Stage-5 fix assessment: did not fix the initial largest discrepancy (identity margin), which stage 5 re-verified from plan fit only; the T-plan (east main/wing strip + west kitchen protrusion) is consistent with Section 7 but remains assumptive/provisional, so footprint fit stays 2.5 (<3 pass gate). Geometry fixes are real in the fresh render vs Photos pp.1/3/9/11: east screened porch now enclosed with dark screen panels, framing columns, door gap and railed stoop (was slab+posts); batten shutters on all upper main and wing-east windows, ground shutters realigned to bay centres; west kitchen wing slimmed/lowered; chimneys now accent (brick). Massing 3.5 (2-storey 3-bay main + 1.5-storey dormered wing in line, kitchen west still bulky), openings 4.0 (regular 3-bay east rhythm, dormers both wing sides), features 3.5, materials 3.5 (red cypress-shingle palette in sculpt; render tool ignores wall texture). No regression; window regularity/bay rhythm and chimney/dormer silhouette checked.
