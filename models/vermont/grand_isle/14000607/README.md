---
nrhp_ref: '14000607'
name: U.S. Inspection Station--Alburg Springs, Vermont
state: vermont
county: Grand Isle
city: Alburg
address: 303 Alburg Springs Rd.
gers_id: 88c7da7b-4bcf-4a58-8e3e-c32f1abc05f2
status: finished
held_reason: null
footprintProblem: none
lon: -73.2124733875
lat: 45.0128327125
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000607
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -73.2124733875
  lat: 45.0128327125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e103e044994d52c0f491efada3814640fabe130e984d52c05915e126a38146408f0bbdb4974d52c0f90670c4a4814640a0b82ddb984d52c058c7f143a581464064ce8eaf984d52c0e162450da6814640db40704b9a4d52c0220a1cbfa68146404667f4fe9a4d52c04d672783a3814640db2c0373994d52c0b3bc06d8a2814640e103e044994d52c0f491efada3814640
  bbox:
  - -73.2125852
  - 45.0127821
  - -73.2123844
  - 45.0129012
publishable: true
---

# 14000607 — U.S. Inspection Station--Alburg Springs, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.30/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: none

## Evidence (nomination Section 7 read; Photos PDF not digitized (placeholder page); photographs embedded in Text PDF viewed instead.)

- 1937 Colonial Revival U.S. Inspection Station, rectangular 1.5-story, running-course brick over wood frame, poured concrete foundation, side-gabled asphalt roof with metal flashing at lower runs.
- Front (east) 3 bays symmetrical: centred elevated entry with concrete stair, 6/6 double-hung windows in end bays with molded trim/concrete sills, brick shiner-course detail above, boxed fascia.
- Original hipped-roof porte-cochere centred on front covering one lane: square wood-clad columns, wraparound frieze lettered 'United States Customs and Immigration', fascia, asphalt hip roof.
- Side elevations 2 bays, upper 6/6 windows, six-part semicircular lunette in each gable end with brick voussoir arch; rear symmetrical with centre brick chimney, small 2/2 upper windows, clapboard storage shed and north bump-out with shed roof.
- Detached 2-bay clapboard garage southwest is a separate footprint, not modelled here.

## Match decision

Chosen 88c7da7b score54 name-sim 0.66 'U.S. Inspection Station', 2.4m; outline = station + porte-cochere + bump-outs. Rejected 1275f627 (47.8m2, 4.4m) as the detached garage footprint. Anchor = footprint ring vertex-mean (-73.2124733875, 45.0128327125),
never the NRHP point (-73.21261556799993, 45.01280620600005).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/ridge 7.6m (1.5-story side-gable, photos); porte-cochere top 5.4m. Overture height 7.0m consistent. Photos PDF not digitized; photos embedded in Text PDF used.
4. Judge gate (stage 3, HELD mean 3.30/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Porte-cochere centred on the front/door axis (v=0.4, was v=-0.9) on square wood-clad outer columns with capital/base blocks plus engaged columns; wraparound frieze with front inscription band and north sign band (plain bands, not modelled lettering). Side/rear openings corrected: south front window + rear door under flat porch on pipe columns, north front pair and bump-out window/east door, rear smaller inner window, small upper 2/2s and clapboard storage shed against the chimney; six-part lunette spokes; shiner-course blocks over the front windows.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
