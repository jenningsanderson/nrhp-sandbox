---
nrhp_ref: '05000006'
name: Palace Theater
state: kansas
county: edwards
city: Kinsley
address: 222 E. 6th St.
gers_id: 878c398c-7000-4223-bee7-9e16b723d565
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; merged footprint, NRHP point offset 181m; theatre modelled
  as east portion
lon: -99.4096819
lat: 37.9230994
eave_height_m: 7.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000006
sculpt: sculpt.py
anchor:
  lon: -99.4096819
  lat: 37.9230994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a7d887ab39da58c0b3637ec921f6424031b1f9b836da58c012c8db0022f642408bb443b236da58c0d6e07d552ef64240fa04f5d239da58c07ddd335c2ef64240a7d887ab39da58c0b3637ec921f64240
  bbox:
  - -99.4097793
  - 37.9229061
  - -99.4095884
  - 37.9232898
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; merged footprint, NRHP point offset 181m; theatre modelled
    as east portion
  sculptor_agent: 51cdd608-4c7e-4f34-97d0-eb1f9e9a299d
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000006 — Palace Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; no judge scores claimed.

## Evidence

1917 two-part commercial block movie theater, 33 ft wide x 150 ft deep, concrete foundation, solid dark-brown brick, SW corner of 6th St/Niles Ave, party wall west with one-story patterned-brick neighbour, parapets front (north) and east, taller rear (south) stage house, three-bay north facade with projecting brick elements, broken parapet: pedimented centre, stepped mirror-image side parapets, limestone egg-and-dart coping, rowlock/soldier brick courses, recessed panel, tripartite 1/1 second-story window, paired double-leaf entrances with paneled transoms flanked by metal poster cases, rectangular metal marquee spanning facade with incandescent outline and Palace name, east elevation six recessed pilaster bays with corbelling/limestone accents, two south-end east doorways, small windows. Photos 1-3 viewed (north front with marquee, west neighbour).

## Match decision

No candidate within 145m of NRHP point (all scores 0.0, point apparently offset ~1 block north). Chosen 878c398c dist 181.0m area 687.1m2, 16.8x42.4m N-S: depth converges with stated 150ft (45.7m), east edge on Niles Ave corner, width exceeds stated 33ft (10.1m) because footprint merges the documented west one-story party-wall neighbour; theatre modelled as east 10.1m portion. Other candidates are E-W commercial blocks inconsistent with 33x150ft theatre plan. Identity_held + merged flagged; verify point offset at finalize.
Anchor = primary footprint ring vertex-mean (-99.40968190, 37.92309940),
never the NRHP point [-99.41064855099995, 37.924768836000055].

## Model / stages / palette / heights

1. Massing rooted in footprint axes (u=east, v=north), explicit dimensions in sculpt.py.
2. Openings/features per Section 7/photos as above.
3. Refinement: bands/cornices/columns/marquee/crosses/steps as documented; lettering not modelled.

Heights eave 7.8 m / total 10.4 m. Palette wall [0.36, 0.22, 0.17, 1],
roof [0.3, 0.28, 0.27, 1], accent [0.85, 0.8, 0.68, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used.

## Fix round (stage 5)

All six east pilaster bays now carry recessed panel/windows (previously only four read). Identity re-checked against kansas-matches candidates: chosen 16.8x42.6 m footprint is the only candidate whose depth converges with the stated 150 ft and whose east edge is on the Niles Ave corner; other candidates (145-172 m from the offset NRHP point) are 10-16 m deep E-W blocks that cannot be the 33x150 ft theatre. Identity remains formally held (point offset 181 m, merged west neighbour) - no geometry change can cure that; modelled east 10.1 m slice unchanged.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 05000006 Palace Theater (independent judge, did not sculpt)

Scores: 4/3/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: Identity/footprint is unverified — the chosen footprint merges the theatre with its west party-wall neighbour and sits 181 m from the offset NRHP point, so the modelled east 10.1 m slice rests on inference, not a confirmed match.
footprintProblem: merged

Evidence checked: Section 7 text and Photos 1-2 in cache-ks1-4; candidate.gltf render. Wall colour is carried by texture, so the renderer's tan default is not scored against the dark-brown brick palette.
Critique: Massing/roof 4 — long 33x150 ft plan, taller rear stage house, broken north parapet with pedimented centre and stepped sides. Openings/bays 3 — tripartite window, paired entrances and poster cases present as single units; east six pilaster bays read as only four narrow windows. Features 4 — facade-spanning marquee, pilasters, coping/corbelling line, recessed panel. Materials/color 3 — dark-brown brick specified, marquee/coping cream; egg-and-dart and rowlock/soldier courses not distinguishable. Footprint fit 2 — merged footprint plus identity_held point offset; depth/corner convergence is plausible but unconfirmed.
Regression/detail check: Openings regular; marquee silhouette correct without faked PALACE lettering; no invented chimneys/dormers.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 4/3.5/4/3/2 = 3.30
Verdict: HELD
Largest discrepancy: Identity/footprint remains unverified: merged west party-wall neighbour and 181 m offset NRHP point; modelled east slice is inference, not a confirmed match.
footprintProblem: merged

Re-judge (independent, did not sculpt/fix): stage-5 render, Section 7/photos cache-ks1-4. All six east pilaster bays now read with panels/windows, curing the openings defect; candidate re-check (depth convergence with 150 ft, Niles Ave corner) is plausible but cannot cure merged/offset identity, so footprint stays 2 and pass bar (footprint>=3) fails. Regression/detail: openings regular, marquee silhouette correct, no faked PALACE lettering, no invented chimneys/dormers.
