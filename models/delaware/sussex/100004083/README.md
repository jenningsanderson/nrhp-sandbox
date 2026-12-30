---
nrhp_ref: '100004083'
name: Allen, Richard, School
state: delaware
county: sussex
city: Georgetown
address: 316 Railroad Ave.
gers_id: 13665b3b-a5ac-4eed-9fc4-cbd67df2f282
overture_version: 2
status: finished
lon: -75.37583078333334
lat: 38.68997165
eave_height_m: 4.0
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004083
anchor:
  lon: -75.37583078333334
  lat: 38.68997165
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000008d5830960ed852c0e1ab6752545843401cb1bbe50fd852c06aa917d753584340289023e70ed852c02c76453a4d584340e63e390a10d852c0566bbccf4c584340f2ecf2ad0fd852c02dded9684a5843407d10b8640bd852c0a955aafa4b58434041f56adb0bd852c02bcc310f4f58434006c94cb30ad852c0c0153f7c4f584340f4b6e3970bd852c0cede196d55584340f98788f60cd852c0db5ec1ec54584340e25cc30c0dd852c02e15658055584340408dd6ac0ed852c05de1b8e7545843408d5830960ed852c0e1ab675254584340
  bbox:
  - -75.375979
  - 38.6897708
  - -75.3756531
  - 38.6901093
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: a56a741c-fb98-442c-ab94-13bcb97ae9c9
  judge_agent: 9007a949-e213-4d24-8c75-247268b664b0
  fix_agent: 47835870-f2d7-4c42-b8aa-25bc8aa8bc1c
  rejudge_agent: 7d11c454-e2d1-4c06-97d4-eb1950839a22
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004083 — Allen, Richard, School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1/2/3.gltf` saved; stage-3 = candidate geometry.

## Evidence
NPS Text Sec.7 + embedded photos pp.37-44; separate Photos PDF not digitized. No Mapillary. Quoted specifics are in the sculpt.py docstring.

## Match decision
Chosen top candidate 13665b3b score 90, dist 0 (point-in), 732.5m2. Identity confident; outline is H-plan + 1964 rear addition.
Anchor = footprint ring vertex-mean (-75.37583078333334, 38.68997165), never the NRHP point.

## Stages / uncertainties
1 massing: 1923 E + 1954 W brick gable wings, white connector/corridor, 1964 flat-roof rear addition. 2 openings: 2x6 grouped windows/outer elevation, garret arches, center doors, 12-window south ribbon. 3 materials: red brick, white connector, dark sign band (no lettering), ramp wall, chimneys, coping. Temporary classroom (non-contributing) excluded. Connector depth inferred.

Stage 5 fix: outer-elevation window groups respaced to two 6-window groups with narrow 0.8 m brick panel between, each under prominent white vinyl panel band above lowered windows with single cast sill; shallow hipped connector/corridor roofs replace flat slabs; boarded quarter-round (east) / half-round (west) garret windows in trim; sign-band letter blocks, stepped ramp wall, white soldier-course/foundation bands, gable returns, and cast-panel band behind 1964 south ribbon added. Lettering itself still not modelled (palette/geometry limit). Render checked vs photos pp.37-44.

## Judge reviews

# Judge review — 100004083 Allen, Richard, School (independent judge, did not sculpt)

Final scores: 3.5/3.0/3.0/3.5/4.0 = 3.4
Verdict: HELD
Largest discrepancy: Outer elevations miss the prominent white vinyl panel band above each 6-window group, and the two groups are spaced with a ~3 m centre gap instead of the documented narrow brick panel between groupings.
footprintProblem: none

Identity: Confident — point-in-footprint, H-plan plus 1964 rear addition outline matches Sec. 7/aerial description; 2002 temporary classroom correctly excluded.

- Massing/roof 3.5: Two parallel brick gable wings (1923 east, 1954 west), white central connector, covered corridor, and flat-roof 1964 rear addition are all present and footprint-true. The connector/corridor roofs are flat dark slabs where Sec. 7 describes a hipped, shallow-pitched connector roof.
- Openings/bays 3.0: 2x6 grouped windows per outer elevation, 12-window south ribbon, centre double door, equipment door, and 1/1 connector window are present with regular rhythm. But grouped windows lack their white panels, group spacing is wrong (above), and garret windows are full dark arches instead of boarded quarter-round (east, flanking chimney) / half-round (west) openings.
- Features 3.0: East-wing chimneys at both gable ends, ramp wall, sign band, and concrete coping present. Sign band is blank (no "RICHARD ALLEN SCHOOL" lettering — the building's main identity feature), no raking cornice/gable returns, ramp wall extends plainly across the connector front.
- Materials/color 3.5: Red brick texture, white-painted connector, and dark roofs are right; connector/corridor read cream trim, and the white soldier-course/foundation paint and window panels are missing.
- Footprint fit 4.0: Model exactly fills the H + rear-addition Overture outline, including the connector's northward projection and the 1964 addition extending west of the west wing, both corroborated by Sec. 7.

## Re-Judge (stage 5, independent re-judge, did not sculpt or fix)
Re-Judge scores: 3.5/4.0/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: The shallow hipped connector/corridor roofs render as large pale pyramids behind the entablature rather than the low grey-shingled hip in the photos, and the sign band has letter blocks rather than "RICHARD ALLEN SCHOOL" lettering.
footprintProblem: none

Stage-5 fixed the initial largest discrepancy: yes — each outer elevation now has two 6-window groups separated by a narrow 0.8 m brick panel (with narrow panels at the ends), each group under a prominent white vinyl panel band with a single cast sill, matching Sec.7 and photos pp.37-44. Massing/roof 3.5: two parallel brick gable wings, white central connector, covered corridor and flat-roof 1964 rear addition footprint-true; connector hip now present per Sec.7 but too pale/prominent (above). Openings/bays 4.0: grouped windows regular with correct spacing/panels/sills, 12-window south ribbon with cast concrete panels, centre double door, equipment door, 1/1 connector window, and boarded garret windows in trim (quarter-round east flanking chimneys / half-round west, though both use the same arch shape). Features 3.5: east-wing chimneys at both gable ends, stepped brick ramp wall, sign band with letter blocks, gable-return blocks, concrete coping; no true raking cornice profile or lettering. Materials/color 3.5: red brick texture, white-painted connector/panels/soldier course/foundation correct; connector roof colour is the main miss. Footprint fit 4.0: exact fill of the H-plan + rear-addition Overture outline, identity confident, 2002 temporary classroom correctly excluded. No regression: added detail (panels, sills, letter blocks, returns) is evidence-based and window rhythm stayed regular. Note: no stage-5 note was appended to README (stage-5 changes are documented in sculpt.py comments only).
