---
nrhp_ref: '77000394'
name: Lewes Presbyterian Church
state: delaware
county: sussex
city: Lewes
address: 100 Kings Highway
gers_id: 4b89de75-7377-4876-bcd7-4177474dcb80
overture_version: 2
status: held
lon: -75.13899644166666
lat: 38.77222804583334
eave_height_m: 5.5
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000394.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000394.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000394
anchor:
  lon: -75.13899644166666
  lat: 38.77222804583334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000008f94884be9c852c07db08c0ddd624340b855b549eac852c06cefae0edb624340475854c4e9c852c03780c86cda6243401d1ec2f8e9c852c08bf4ec03da624340b94780e4e7c852c07476d77ed7624340cb0e9656e8c852c0bc28d599d66243405ae322ade7c852c04bcf4fccd5624340a7f397cce7c852c0b1ae658dd562434045717d0ee2c852c07e294d94ce6243407c4b9418dfc852c03af4cc81d4624340c398993ee0c852c0e6c127e7d5624340827bf9f8dfc852c069fc6772d6624340fe518a0ce1c852c0cdd545c0d7624340b0b44247e1c852c06810d54ad7624340bcd28d0be2c852c085991139d8624340747f5072e2c852c08080b56ad7624340d3c9085ee3c852c0c1b1c288d8624340d913138ae3c852c0b51dae30d8624340baf42f49e5c852c0498f954eda624340ae186481e5c852c0cc8756ddd9624340c0c5d4a7e6c852c07855b142db624340aeb607c6e6c852c09c734b06db624340959c137be8c852c00c6b7418dd624340c493ddcce8c852c018bd0974dc6243408f94884be9c852c07db08c0ddd624340
  bbox:
  - -75.1392998
  - 38.7719293
  - -75.1386167
  - 38.7723723
footprint_problem: too-big
publishable: false
held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
  iteration continues; merged footprint with fellowship addition; church in NW portion
  only
quality:
  verdict: HELD
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.7, verdict HELD); ships with quality noted,
    iteration continues; merged footprint with fellowship addition; church in NW portion
    only
  sculptor_agent: 8db8abf3-b3b5-440b-8cc6-2090272ab8c6
  judge_agent: 7dcc6106-2f7d-469f-ac42-57a23520434b
  fix_agent: 1ee56f44-cd07-492d-a8b8-4b7bc39359dd
  rejudge_agent: 0e5a946a-9238-49fc-b99a-e350cde20d4a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000394 — Lewes Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7 pp.3-4; Photos pp.1-10 (exterior p.1 only for extant church; p.3 demolished 1728 brick church excluded). Form: White frame 1832 meeting-house sanctuary (45x37 ft) pedimented gable roof, 3 Gothic pointed windows/side, corner pilasters + eave brackets, square west tower/vestibule widened 1931, closed louvered belfry + short octagonal steeple (1947), recessed east chancel.
Full quoted specifics are in the `sculpt.py` docstring. No Mapillary used
(NPS photos sufficient for principal elevations; unseen elevations follow
documented bay rhythm and are labelled inference there).

## Match decision

Chosen 4b89de75-7377-4876-bcd7-4177474dcb80 v2, score 58.5, dist 6.5 m, area 1210.9 m2, Overture name exactly 'Lewes Presbyterian Church', class church - identity confident. Footprint merged with large Sunday-school/fellowship addition SE (footprint extends ~34 m SE of anchor); historic church modelled only in NW portion, addition not modelled per complex rule. Anchor unverified (merged).
Anchor = footprint ring vertex-mean (-75.13899644166666, 38.77222804583334), never the NRHP point
[-75.13937507499998, 38.77231504100007]. Overture release 2026-12-16.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Lewes Presbyterian Church, height 5.620728015899658.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays, dormers/chimneys/porch/tower
   features per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), cornices/bands,
   brackets/shutters/awnings as documented.

Heights: eave 5.5 m, total 15.8 m. Sanctuary eave 5.5/ridge 8.6m, steeple total 15.8m from Photo p.1 proportion vs 45x37ft sanctuary; Overture height 5.62m is merged-block height, not used.
Uncertainties: merged/too-big (Sunday-school addition); see match decision. Status held pending
independent judge (finalize sets finished/held).

## Stage 5 fix round (judge HELD 3.5)
Largest discrepancy is the merged Sunday-school/fellowship addition in
the 1210.9 m2 footprint; per the complex rule the addition remains
unmodelled and the historic church stays in the NW portion, so footprint
fit remains capped until Overture splits the footprint. Geometry fixes
per Photo p.1: belfry narrowed 5.2x4.7 m -> 4.0x4.0 m with narrower
louvered arches and a trim pediment/cornice band, steeple cone slimmed
(r 1.65 -> 1.18 m) for the tall slender spire read; double-sash windows
added in both sanctuary pediments (Section 7); balcony deck + railings
added over the widened vestibule; neo-Georgian door pediment added.
Render checked vs Photo p.1: spire/belfry now slender, balcony rails
visible; render tool views from SE so west-front detail is partly hidden.

## Judge reviews

# Judge — 77000394 Lewes Presbyterian Church (independent, did not sculpt)

Final scores: 3.5/4.0/3.5/4.0/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Footprint is merged with the large Sunday-school/fellowship addition (1210.9 m2 vs ~45x37 ft sanctuary), so footprint fit fails despite correct NW placement of the historic church.
footprintProblem: merged

- Massing/roof 3.5: Pedimented-gable sanctuary, square west tower with widened vestibule, recessed east chancel and octagonal steeple present per photo p.1; belfry/steeple too wide and stubby versus the tall slender spire and narrow louvered belfry in the photo.
- Openings/bays 4.0: Three tall pointed windows per side wall, west door and lancet, belfry arches and chancel Gothic windows regular and documented; pediment double-sash windows missing.
- Features 3.5: Corner pilasters, eave brackets, pent-eave bands, flue and finial present; balcony/railing over vestibule and belfry pediment detail crude/absent.
- Materials/color 4.0: White clapboard palette with dark roof matches photo p.1 (render tool ignores wall texture, judged from sculpt palette).
- Footprint fit 2.5: Historic church correctly modelled only in NW portion, but GERS footprint extends ~34 m SE into the addition; anchor is merged-block vertex-mean, unverified.
- Identity: Confident — Overture name exactly 'Lewes Presbyterian Church', class church; demolished 1728 brick church (photo p.3) correctly excluded.

## Re-Judge (independent, stage-5, did not sculpt or fix)
Re-Judge scores: 4.0/4.0/4.0/4.0/2.5 = 3.70
Verdict: HELD
Largest discrepancy: Footprint merged with the large Sunday-school/fellowship addition (1210.9 m2 vs ~45x37 ft sanctuary); historic church modelled only in the NW portion, addition unmodelled.
footprintProblem: merged

Stage-5 fix assessment: did not fix the initial largest discrepancy (merged footprint), which cannot resolve until Overture splits it; per complex rule the addition correctly remains unmodelled, so footprint fit stays 2.5 (<3 pass gate) and verdict is HELD despite mean 3.70. Geometry fixes verified in fresh render vs Photo p.1: belfry narrowed to 4.0x4.0 m with narrower louvered arches and trim band, octagonal steeple slimmed (r 1.18 m) so spire now reads tall/slender, not stubby; double-sash windows added in both sanctuary pediments; balcony deck + railings over widened vestibule and neo-Georgian door pediment added. Massing/openings/features/materials each 4.0: pedimented sanctuary, square west tower, recessed chancel, three tall pointed windows per side regular and documented, corner pilasters/eave brackets/finial, white clapboard palette with dark roof (render ignores wall texture, judged from sculpt palette). Identity confident by exact Overture name; demolished 1728 brick church correctly excluded. No regression; silhouette detail (spire vs finial, belfry) checked.
