---
nrhp_ref: 85000687
name: Loa Tithing Office
state: utah
county: wayne
city: Loa
address: 100 West and Center St.
gers_id: 1a48605c-23ac-423b-890a-f1165ee7c6ae
overture_version: 4
status: finished
lon: -111.64465888888888
lat: 38.40188691111111
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000687.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000687.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000687
anchor:
  lon: -111.64465888888888
  lat: 38.40188691111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000d297947142e95bc00efc03407033434056968d7340e95bc09db6eb4a7033434074f4537740e95bc043db7b0272334340cc92a57b42e95bc01f61bdf67133434002333a7b42e95bc061f426d07133434025091dcf42e95bc0377579ce713343409c6a2dcc42e95bc0c663ab70703343409df7ff7142e95bc0f0e2587270334340d297947142e95bc00efc034070334340
  bbox:
  - -111.6447027
  - 38.4018631
  - -111.6445588
  - 38.4019168
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 780bb1bf-f2c7-4a12-bff1-fbeb60102309
  judge_agent: 35796838-de68-470f-9dfa-60fd43e0add4
  fix_agent: 2408df0a-deaa-46d9-b5c0-7fc39eb3ced5
  rejudge_agent: 583e1246-d275-4ed0-8d73-d15036cc7028
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
footprint_problem: none
---

# 85000687 — Loa Tithing Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Loa Tithing Office (1897), 100 West & Center, Loa. Section 7 + Photos pp.1,3 viewed. One-story brick rectangular temple-form Greek Revival, volcanic rock foundation, gable roof boxed cornice returns, gable end to street (west), centered door hip-roof porch slender piers jigsaw decoration diagonal balusters, 2 windows south, door+window north with gable porch, single east gable window, raised brick arches, 2/2 sash, transoms, brick chimney.

## Match decision

Top candidate point-in score 114.3, name 'Loa Tithing Ofice' sim 0.97, 70m2 12.6x5.9m E-W temple form. Decisive margin.
Anchor = footprint ring vertex-mean (-111.64465888888888, 38.40188691111111), never the NRHP
point [-111.64458876799995, 38.40189925800007]. Footprint 70.1 m2, dist 0.0 m,
score 114.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name 'Loa Tithing Ofice'.
Duplicate-GERS check within tranche UT-4: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/chimneys/signage panels as documented; lettering not modelled.

Heights: eave 4.0 m, total 6.6 m. Eave 4.0/ridge 6.6m photo; Overture 3.34m approx. eave undershoot.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 85000687 Loa Tithing Office (Utah, wayne)

Independent judge (did not sculpt this model), UT-4 tranche. Rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared against nomination Section 7 text and photos in the UT-4 evidence cache, plus the building README match/evidence notes. Very critical pass; renderer painter-sort diagonal artifacts were not scored as geometry. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

## Scores (/5)

- Massing/roof: 4/5
- Openings/bays: 4/5
- Features: 3/5
- Materials/color: 3/5
- Footprint-fit: 4/5

Final scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: The identity-defining west porch is under-built: only two corner columns, no arched jigsaw decoration/diagonal balusters, and a rail run across the front, so it reads as a lean-to rather than the photographed porch.
footprintProblem: none

## Critique

- Temple-form one-story brick block, gable end to street, boxed-cornice massing and chimney are convincing; roof overhang is heavy and cornice returns are not actually modelled.
- Fenestration matches Section 7 well: centred west door, two south windows, north door+window, single east window; raised brick arches and transoms are missing, windows are plain X-divided rectangles.
- Brick texture is present but colour renders pale tan rather than red brick; volcanic-rock foundation is a pale accent slab and the chimney is an oversized pale block, not brick.

## Fix instructions (next round)

- Rebuild porch with four slender piers, arched jigsaw spandrels and diagonal balusters, with a centred opening in the rail at the steps; add the north gable porch distinctly.
- Add raised brick arches/transoms over 2/2 sash, cornice returns, darker red brick, dark volcanic-rock foundation and a slimmer brick chimney.
