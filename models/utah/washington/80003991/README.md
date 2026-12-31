---
nrhp_ref: 80003991
name: Washington Relief Society Hall
state: utah
county: washington
city: Washington
address: 100 West and Telegraph Sts.
gers_id: 4bb58e5c-6cc5-4341-a7a5-4f5329ee4136
overture_version: 2
status: finished
identity_held: false
lon: -113.51132221666666
lat: 37.13005068333333
eave_height_m: 4.8
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003991.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003991.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003991
anchor:
  lon: -113.51132221666666
  lat: 37.13005068333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007227220db8605cc0d01731a2a390424001e20918b8605cc0b0aa5e7ea7904240f475cf70b9605cc0b6af4d74a7904240ad985b6bb9605cc0a5ee6f75a59042409a6c4d04bb605cc08274b169a59042401def44ffba605cc04762388da39042407227220db8605cc0d01731a2a3904240
  bbox:
  - -113.5114146
  - 37.1299912
  - -113.5112336
  - 37.1301115
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 80003991 — Washington Relief Society Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

L-plan stuccoed adobe hall: 1875 east wing (Greek Revival temple-form gable-end street facade, symmetrical piercing, moulded cornice with returns, lava-rock foundation) + c.1904 west wing addition, low gable roofs; photo p.1 viewed main elevation from Telegraph St: gable front, central door, paired windows.

## Match decision

Top candidate ac767302 'Passport Wholesale Furnishings' (1115 m2) rejected as wrong building ~500 m west. Reassigned to 4bb58e5c L-shaped 149 m2 trace at SE corner Telegraph/100 West (75 W Telegraph), published coords 37.1300,-113.5113; L plan matches nomination.
Anchor = footprint ring vertex-mean (-113.51132221666666, 37.13005068333333), never the NRHP point
[-113.51698590599995, 37.12994452800007]. Footprint 149.4 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stucco wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 7.2 m. Eave 4.8/ridge 7.2 m one tall story from photo vs ~13.5 m wing length.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Moulded cornice returns and lava-rock foundation are simplified; L-plan, temple-form gable front with central door and paired windows match photo p.1.
footprintProblem: none
Regression check: Windows tall/regular, low gable roofs correct, chimney present, no floating features; X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. L-shaped 149 m2 trace at published coords matches nomination plan; stucco cream wall correct. All categories meet the bar.
