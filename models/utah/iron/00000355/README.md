---
nrhp_ref: 237
name: Lyman, William and Julia, House
state: utah
county: iron
city: Parowan
address: 191 S. Main St.
gers_id: c30d43ff-914f-4ae6-8821-5dc47df9308c
overture_version: 3
status: held
lon: -112.82712345
lat: 37.839473733333335
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000355.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000355.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000355
anchor:
  lon: -112.82712345
  lat: 37.839473733333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f7bf6db7ee345cc01d554d1075eb42402c5d667def345cc0f4d59f0e75eb4240979d8f7cef345cc01e6ff25b74eb42402b4025f8f0345cc0ca70975874eb424061e0b9f7f0345cc05fd4491174eb4240f612be52f1345cc0cb14731074eb4240cc931051f1345cc0967db2bd71eb4240928433aeee345cc0a8ba91c371eb4240f1a375afee345cc0ef4cb21f73eb4240f74c405dee345cc0840c892073eb424021cced5eee345cc0772a85e574eb4240f7bf6db7ee345cc0e26aaee474eb4240f7bf6db7ee345cc01d554d1075eb4240
  bbox:
  - -112.8272292
  - 37.8394086
  - -112.8270486
  - 37.83951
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
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 054d74d9-f3c5-4d7d-bcc0-6c8fa91f3f0b
  judge_agent: ff025252-0902-4e26-b4f8-a06f5512466e
  fix_agent: 6eecc57c-7366-4f18-af5b-41978f704142
  rejudge_agent: 0a4e1e68-7e18-4675-be08-7e5bd4cabe60
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 00000355 — Lyman, William and Julia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Lyman House c.1895, 191 S Main, Parowan: 1.5-story painted soft-fired brick Victorian Eclectic central-passage house, 14in brick walls, west 3-bay symmetrical facade, gable roof with N/S gable ends, cornice returns/dentils, 3 gable dormers with Gothic bargeboards, 2 corbelled chimneys on ridge, central rebuilt 2-story west porch (Ionic columns, balustrade), single-story south bay with flat roof/balustrade, rear (east) 1.5-story L addition + 1-story shed kitchen. Text Section 7 + Photos pp.1-8 viewed.

## Match decision

Nearest candidate c30d43ff (7.2 m, score 32.8, 143 m2) chosen over near-tied 45605969 south (7.7 m, 32.3, plain rectangle): chosen irregular outline has east rear ell/bay protrusion matching Section 7 rear L addition and south bay, west edge aligned to Main St. Margin tiny, anchor unverified.
Anchor = footprint ring vertex-mean (-112.82712345, 37.839473733333335),
never the NRHP point [-112.82725724999995, 37.83934957900004]. Footprint 142.6 m2, dist 7.2 m,
score 32.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None.
Duplicate-GERS check within tranche UT-2: chosen GERS
used by this model only (district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage panels/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 7.2 m. Eave 4.6/ridge 7.0 m from photo proportion (1.5 story, dormers); Overture height 5.1 m is between eave and ridge, not used directly.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (judge fix round)

Central rebuilt 2-story west porch completed (upper deck, Ionic columns/capitals, entablature, hip cap, rails), west 3-bay upper sash, dormer bargeboards/discs, dentil brackets and cornice returns, south bay windows/belt with balustrade, rear L addition sash plus shed kitchen, regular side sash; panelised walls, painted-brick texture retained. Footprint near-tie identity remains held pending verification at 191 S Main, GERS unchanged.

## Judge reviews

# Judge review — 00000355 Lyman, William and Julia, House (iron County, Utah)

Independent judge (did not sculpt this model), 2026-12-30. Rendered
`candidate.gltf` with `pipeline/render_gltf_png.py` and compared against the
nomination Photos/Section 7 in the UT-2 evidence cache and the building
README. Wall texture/colour judged from the model's embedded texture and
sculpt palette (the PNG renderer does not draw the wall texture); roof,
trim, accent, massing and openings judged from the render.

Scores (each /5):
- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 3/5
- Footprint fit: 2/5

Final scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: West 3-bay symmetrical facade with central rebuilt 2-story Ionic porch/balustrade does not read; dormers sit at the rear, south bay is a blank box, and the match was a near-tie (32.8 vs 32.3).
footprintProblem: unsure-match

Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Specific fix instructions
1. Verify chosen footprint vs the near-tied southern rectangle at 191 S Main.
2. Face the 3 gable dormers with Gothic bargeboards to the west, add 2-story porch with Ionic columns/balustrade and cornice returns/dentils.
3. Add south bay flat roof/balustrade, rear L addition + shed kitchen, regular sash; painted soft-fired brick, not plain tan.

## Re-judge — stage 5 (independent, 2026-12-30)

Independent re-judge (did not sculpt/fix/judge this model originally).
Rendered `candidate.gltf` (= `rounds/stage-5.gltf`, verified identical)
and `rounds/stage-3.gltf` with `pipeline/render_gltf_png.py`; compared
against cache-ut2 nomination Photos/Section 7 evidence, README
(incl. Stage 5 notes) and prior JUDGE.md above. Wall texture/colour
judged from embedded texture + sculpt palette (PNG renderer does not
draw wall texture and triangulates panels); massing/openings/features
from render. Categories: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean >= 3.5, no category < 3,
footprint fit >= 3.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Near-tie footprint identity held at 191 S Main; west 3-bay facade/2-story Ionic porch not legible in render viewpoint, roof reads hip rather than N/S gable.
footprintProblem: unsure-match
Regression check: No regression vs stage-3: porch/dormer bargeboards/south-bay balustrade added, openings regular; identity unchanged.
