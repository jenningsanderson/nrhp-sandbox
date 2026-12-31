---
nrhp_ref: '03001164'
name: Hill, Ira, House
state: vermont
county: Grand Isle
city: Isle La Motte
address: 2304 Main St.
gers_id: b81071a5-b921-42eb-8891-4e1b8407cf47
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Ell east ground
  floor is a crowded, overlapping row (windows at u=-8.3 and -7.9 overlap; flanked-door pairs do not flank
  their doors) and the clapboard connecting wall is recessed 2.6 m behind the stone section, so the documented
  stone-south/clapboard-north east facade reads as a stepped, cluttered wall rather than one eaves-front
  facade; corrugated-metal ell roof is the same dark material as the asphalt main roof.
footprintProblem: merged-complex
lon: -73.33901027499999
lat: 44.8774199625
eave_height_m: 7.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001164
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Ell east ground
    floor is a crowded, overlapping row (windows at u=-8.3 and -7.9 overlap; flanked-door pairs do not
    flank their doors) and the clapboard connecting wall is recessed 2.6 m behind the stone section, so
    the documented stone-south/clapboard-north east facade reads as a stepped, cluttered wall rather than
    one eaves-front facade; corrugated-metal ell roof is the same dark material as the asphalt main roof.
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: d02e5bb5-10b5-4293-81a1-24e793446d77 (stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.0
sculpt: sculpt.py
anchor:
  lon: -73.33901027499999
  lat: 44.8774199625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ec6f6479b25552c0067a4db4507046407ac8efc8b35552c0893ec4ab51704640bb97a02bb65552c0627bd22e4b70464021f3b7f3b35552c0b14c648b4970464034677dcab15552c0b4dd4e6c4f704640b2eabd42b05552c01faee64a4e7046402fb319f1ae5552c0be2374e151704640bd7b3661b15552c0edfdfcad53704640ec6f6479b25552c0067a4db450704640
  bbox:
  - -73.3392438
  - 44.8772444
  - -73.3388026
  - 44.8775537
publishable: false
---

# 03001164 — Hill, Ira, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; independently judged HELD, mean 3.00/5,
see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4 geometry, judge gate). Stage-5 = candidate, verified
by no-argument `uv run python sculpt.py` exit 0 with candidate/stage-5 hash
match on 2026-12-30, rendered against the nomination photos, with a
regression/detail check against stage 3. **Stage-5 pending independent
re-judge; no self-score claimed.** footprintProblem: merged-complex

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- 1822 vernacular limestone house by James Ritchie, 2.5-story eaves-front main block, 3x2 bays, 4-in-12 asphalt gable roof, molded cornice with returns, quarry-faced random-range ashlar, brick chimneys flush at centre of each gable end.
- Full-width two-story covered wooden porch on east (front) facade, 6 ft deep, turned posts with curved brackets, scrolled second-story balustrade, 3 bays per level; paired half-light main entry, flanking doors partly blocked to windows, paneled doors + centre window above.
- North gable: three pairs of 2/2 sash, successively shorter by level. South gable: c.1880 two-story Italianate bay window (3 windows per level, curved roof between, brackets).
- Large 2-story ell south from main block (former c.1822 stone barn, raised/connected c.1840): stone south end, wood clapboard east connecting wall with many openings (6 uneven second-floor windows, 2 doors with flanking windows), corrugated metal roof, asymmetrical longer shallower west slope.
- Photos: stone main block + long ell forming diagonal L along street; austere masonry, small regular sash.

## Match decision

REASSIGNED to b81071a5 'Ira Hill House' name-sim 0.71, 469.5m2 diagonal L = main block + ell, 39.6m from NRHP point (point sits by town hall). Rejected top-scored e3fcc7ed (50.6m2, 4.4m, outbuilding-scale) and 2f944ebf 'Isle La Motte Town Hall' (13.2m) as neighbours, not this house. footprintProblem merged-complex. Anchor = footprint ring vertex-mean (-73.33901027499999, 44.8774199625),
never the NRHP point (-73.33862966899994, 44.877836356000046).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Main eave 7.2m/ridge 9.4m (2.5 stories, 4-in-12 roof), ell eave 6.4m/ridge 8.4m (2 stories); Overture height 8.7m consistent.
4. Judge gate (stage 3, HELD mean 3.00/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Ell rebuilt: stone barn section full width with three post-and-beam openings (blocked pair / door / plank doors) and hay door; clapboard east connecting wall recessed to the west half of the south facade with six uneven upper windows and the documented ground-floor doors/windows; asymmetrical ell roof with long shallow west slope; austere ell south gable (four covered windows + two gable, none below) and stone west wall openings. Italianate bay rebuilt on the south facade east of the ell, three windows a level with curved-roof band and bracketed cornices. East facade asymmetrised northward with Masonic datestone; north gable three successively shorter pairs; west facade three windows + blocked balcony door; main roof lowered to the documented 4-in-12.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
