---
nrhp_ref: 09000187
name: Harris-Murrow-Trowell House
state: georgia
county: screven
city: Oliver
address: 473 Old Louisville Rd.
gers_id: 1c3f66b9-1101-44fb-860c-780435749936
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; reassigned score7.4
lon: -81.53045412
lat: 32.51820097
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09000187.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09000187.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09000187
sculpt: sculpt.py
anchor:
  lon: -81.53045412
  lat: 32.51820097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006ce1c336f36154c010165ffe5442404095a2f034f46154c0161b4ef4544240403c889d29f46154c09b7ba3b15142404019a48570f16154c0356e7bcc51424040ba9b4c81f16154c07a50508a56424040e95ecc3bf36154c0da588979564240406ce1c336f36154c010165ffe54424040
  bbox:
  - -81.5305302
  - 32.5181181
  - -81.5303613
  - 32.518266
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; reassigned score7.4
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09000187 — Harris-Murrow-Trowell House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no file).
Status held: stage-5 fix applied, awaiting independent re-judge. Stage-3 judge: 3/3/3/3/2 = 2.80 HELD, footprintProblem unsure-match, leaveOffMap identity_held.

## Evidence

c.1888-89 balloon-frame T-shaped gabled-wing cottage, moderately pitched standing-seam gable roof, boxed eaves, gable-end return, brick ridgeline chimney, clapboard, six-over-six windows, brick pier foundation, partial-width hip porch with square Doric columns and balustrade, entrance with three-light sidelights and Doric pilasters, two (once floor-length) windows in front gable end, west elevation two windows, east one, north rear deck/door, attached c.1930s side-gable tenant house at rear. Photos PDF is a 1-page not-digitized placeholder; text + photo captions only, no Mapillary panoramas within 300 m.

## Match decision

Chosen GERS `1c3f66b9-1101-44fb-860c-780435749936` v4, score 7.4, dist 32.6 m,
area 221.2 m², sources Microsoft ML Buildings. identity_held REASSIGNED: chosen candidate 1, score 7.4, dist 32.6 m, area 221.2 m2, 15.8x16.4 m axis-aligned T/L plan north of NRHP point, size/orientation (front south per captions) converge with cottage+attached tenant house. Nearest candidate 0 (score 28.5, dist 11.5 m, 55.1 m2 rotated 7.2x7.7 m) explicitly rejected: too small for cottage+tenant and diagonal to documented south front. Identity confidence: HELD, judge/coordinator must verify.
Anchor = footprint ring vertex-mean (-81.53045412, 32.51820097), never the NRHP point
(-81.53034698099998, 32.51782630400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, signs/statue
   as documented; lettering not modelled.

4. Judge gate (stage-4, no geometry change): 3/3/3/3/2 = 2.80 HELD, footprintProblem unsure-match, leaveOffMap identity_held. Largest discrepancy: footprint identity unverified (reassigned score 7.4/32.6 m); T-plan gabled wing not distinct, lattice skirting missing.
5. Fix (stage-5, = candidate): model fix only: projecting front gabled wing vs recessed lower west rooms (notch + separate eaves), lattice skirting under wing; identity NOT resolved by geometry -- identity_held/leaveOffMap remain for coordinator verification. Regression check vs stage-3: no complexity added beyond the judge's largest discrepancy/evidence; window regularity/silhouette preserved.

Heights eave 3.7 m / total 6.4 m from nomination form, story count and
photo proportion (see sculpt.py SPEC note). Palette WALL [0.92, 0.91, 0.87, 1], ROOF [0.55, 0.57, 0.58, 1],
ACCENT [0.35, 0.25, 0.2, 1], texture wood. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow the documented rhythm. Mapillary
panorama search returned no panoramas near this site and was not used — NPS
text/photos were the evidence (text-only where Photos PDF is a not-digitized
placeholder, noted above).

## Judge reviews

# Judge review — georgia/screven/09000187

Independent judge (Georgia j-ga13/14, separate from sculptor, LOCAL ONLY).
Method: read nomination Section 7/description and photos from cache-ga13 (text-only where Photos PDF is a not-digitized placeholder, noted below), viewed candidate render vs evidence, checked README match decision. Wall texture renders beige/pale in the PNG renderer, so materials judged from sculpt palette/spec plus roof/trim colours. No sculpt.py edits.
Rubric order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint identity is unverified — reassigned candidate (score 7.4, 32.6 m) with the nearest candidate rejected, so the model may sit on the wrong building; model-wise the T-plan gabled wing is not distinct from the west rooms
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint (score 7.4, 32.6 m, nearest 55.1 m2 candidate rejected as too small) — verify identity before publishing

Text + photo captions only (Photos PDF not-digitized placeholder, no Mapillary within 300 m per README). Against Section 7 the model has the partial-width hip porch with square Doric columns and balustrade, five steps, entrance with sidelight/pilaster strips, two once-floor-length front-gable windows, west two / east one 6/6 windows, north door/deck, brick ridgeline chimney, brick piers and attached rear tenant house. Massing is a full-width rectangle with two gable roofs rather than a readable T-shaped gabled-wing cottage, and lattice skirting is missing. Clapboard/standing-seam palette plausible. Footprint fit capped at 2: identity_held reassignment is defensible on size/orientation but unproven.
Regression/detail check: window counts follow Section 7 elevations and stay regular; chimney present, no dormers/signage invented.

## Re-judge (rj-ga13/14, separate agent, LOCAL ONLY)
Method: re-read cache-ga13 Section 7/photo captions (text-only, Photos PDF not-digitized placeholder), rendered candidate.gltf (= stage-5, hash differs from stage-3) and compared vs evidence/README match. No sculpt.py edits.
Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: footprint identity remains unverified — reassigned candidate (score 7.4, 32.6 m) with the nearest candidate rejected, so the model may sit on the wrong building
footprintProblem: unsure-match
leaveOffMap: identity_held reassigned footprint (score 7.4, 32.6 m, nearest 55.1 m2 candidate rejected as too small) — verify identity before publishing

Stage-5 model fix partially verified: projecting front gabled wing vs recessed lower west rooms and lattice skirting under the wing are now present, improving the T-plan reading, but roofs still merge into a full-width mass and the attached rear tenant house is weakly distinct. Porch with square Doric columns/balustrade, five steps, sidelight/pilaster entrance, front-gable windows, west two/east one 6/6 windows, north door/deck, brick chimney/piers match Section 7 in kind. Geometry cannot resolve identity; footprint fit stays capped at 2.
Regression/detail check: window counts follow Section 7 and stay regular; chimney present, no dormers/signage invented; no regression vs stage-3.
