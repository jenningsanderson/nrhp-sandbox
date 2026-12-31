---
nrhp_ref: 82004116
name: Star Theatre
state: utah
county: carbon
city: Price
address: 20 E. Main St.
gers_id: 96d13071-9e85-4c8d-a5c1-5871ec4c4c75
overture_version: 3
status: held
lon: -110.81012993333333
lat: 39.599922316666664
eave_height_m: 9.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004116.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004116.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004116
anchor:
  lon: -110.81012993333333
  lat: 39.599922316666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000274f594dd7b35bc05a95e93ccfcc4340d12ae917dbb35bc00d9c7d2fcfcc4340e96cb713dbb35bc03e88ae55cccc43403d540905dbb35bc05531957ec2cc4340c7180e3ad7b35bc0a22a018cc2cc43403370404bd7b35bc0559632bacdcc4340274f594dd7b35bc05a95e93ccfcc4340
  bbox:
  - -110.8102474
  - 39.5996855
  - -110.8100114
  - 39.6000744
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 82004116 — Star Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story flat-roof brick Star Theatre, Classical Revival north facade: 3 bays divided by 4 fluted Corinthian pilasters, 3 round-arch windows/bay on second story with concrete moldings, cast theatre masks in panels, elaborate entablature with modillions/dentils/egg-and-dart, parapet with blind balustrade, plum brick. Photos pp.1-4 viewed: marquee/sign tower later, arched facade detail. Lettering/marquee not modelled as historic fabric.

## Match decision

Nearest candidate 96d13071 (849.9 m2, 9.9 m, score 30.1, 20.2x43 m theatre-depth block) chosen over merged a42d9fe2 (1905 m2 block outline, also Bryner candidate). Identity held: footprint may include adjacent commercial depth.
Anchor = footprint ring vertex-mean (-110.81012993333333, 39.599922316666664), never the NRHP
point [-110.81005199099997, 39.59959747600004]. Footprint 849.9 m2, dist 9.9 m,
score 30.1, sources ['OpenStreetMap'], name Office Equipment Company.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 9.0 m, total 9.6 m. Parapet 9.0/total 9.6 m from facade proportion; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest judge discrepancy addressed first, then regression/detail pass: north facade rebuilt readable: 3 bays x 3 enlarged round arches, 4 fluted pilasters with capitals/bases, mask panels with discs, modillion/dentil entablature, blind-balustrade parapet, plum brick, dark glass; theatre depth/footprint remains held. Materials: dark glass accent (was light limestone/beige, windows unreadable), corrected wall/roof tones; regular window rhythm kept, no irregular overlapping openings added. `rounds/stage-5.gltf` = candidate built by clean final `sculpt.py`; rendered and viewed. Held/footprint flags unchanged where noted.

## Judge reviews

# Independent judge — 82004116 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 1/5
- Features: 1/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/1/1/2/2 = 1.60
Verdict: HELD
Largest discrepancy: Long blank box with no readable Classical Revival north facade: 9 round-arch windows, Corinthian pilasters, masks and entablature absent.
footprintProblem: unsure-match

Fix instructions: Verify theatre footprint/depth; build north facade 3 bays x 3 round arches, 4 fluted pilasters, mask panels, modillion/dentil entablature, blind-balustrade parapet, plum brick.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Long blank box remains: 3x3 round-arch facade, Corinthian pilasters, masks and entablature are garbled/token at the end elevation and plum brick reads beige; theatre-depth footprint unverified.
footprintProblem: unsure-match
Regression check: Marginally improved vs stage-3 (some facade geometry at end); no regression elsewhere, but identity features still absent at readable scale.
