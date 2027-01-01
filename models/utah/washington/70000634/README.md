---
nrhp_ref: 70000634
name: Old Washington County Courthouse
state: utah
county: washington
city: St. George
address: 85 E. 100 North
gers_id: 6fa507f2-c243-438d-8176-1d817a45b04f
overture_version: 2
status: held
identity_held: true
lon: -113.581452525
lat: 37.1109881
eave_height_m: 10.6
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000634.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000634.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000634
anchor:
  lon: -113.581452525
  lat: 37.1109881
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000097ad50ff34655cc0b8f8252c3b8e4240dd7e541e38655cc000bf901f3b8e42401f29c70938655cc00cc62d8b2e8e4240a3b72eeb34655cc0c4ffc2972e8e424097ad50ff34655cc0b8f8252c3b8e4240
  bbox:
  - -113.5815502
  - 37.1107954
  - -113.5813549
  - 37.1111808
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 70000634 — Old Washington County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1866-76 courthouse 36'4 x 40'4 ft: basalt basement (jail cells), two salmon-red brick stories above, centered cupola with gallows tower, square-built design; photo p.1 viewed looking north: symmetrical front, two-column pedimented portico with balcony and COURT HOUSE sign, wide entrance stairs, hip roof, domed cupola with weathervane, regular sash windows.

## Match decision

Candidate 6fa507f2 score 39.1, 0.9 m, margin 20.1, but 718 m2 merged trace (17x43 m) far larger than documented 11.1x12.3 m block; documented block modelled at north end of trace, identity_held for portion-within-merged-trace.
Anchor = footprint ring vertex-mean (-113.581452525, 37.1109881), never the NRHP point
[-113.58134665199998, 37.11080582900007]. Footprint 717.5 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 10.6 m, total 16.8 m. Basement+2 stories eave 10.6, hip ridge 13.2, cupola dome top 16.8 m from photo vs 11.1 m width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 2.90, identity-held)

Basalt basement in dark accent vs salmon brick, pedimented portico (gable
pediment, balcony rail between columns) replacing shed/pyramid portico roof,
white colonnaded cupola in trim with railing ring, white dome cone and vane,
chimney seated/smaller. Identity stays HELD: documented block modelled at
north end of merged trace, placement within trace unproven. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3/2.5/2 = 2.90
Verdict: HELD
Largest discrepancy: Identity-held: cache evidence proves the documented 36'4x40'4 ft courthouse form but does NOT prove the modelled north-end portion of the 718 m2 merged trace is the correct placement, so identity stays HELD. Model also has a flat shed portico roof instead of pedimented portico, red/dark cupola instead of white colonnaded cupola with railing, and cream basement instead of basalt.
footprintProblem: merged
Regression check: Windows regular, hip roof and cupola silhouette present, portico open with stairs/balcony; no floating features. Sign lettering absent (acceptable).
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Salmon brick ok; basalt/white-cupola palette absent. Footprint 718 m2 vs documented ~136 m2 block. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/4/4/2.5 = 3.60
Verdict: HELD
Largest discrepancy: Identity-held: cache proves documented 36'4x40'4 courthouse form but does NOT prove modelled north-end portion of 718 m2 merged trace is correct placement, so identity stays HELD.
footprintProblem: merged
Regression check: Stage 5 vs 3: white colonnaded cupola with railing/dome, pedimented portico/balcony/stairs and dark basalt basement now present; windows regular, no floating features.
Justification: Scores reach bar but identity/footprint gate fails (merged trace vs ~136 m2 block); ships held.
