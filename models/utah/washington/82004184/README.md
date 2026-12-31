---
nrhp_ref: 82004184
name: Forsyth, Thomas, House
state: utah
county: washington
city: Toquerville
address: Off UT 15
gers_id: 05b7df3d-3bcd-4ee3-8dac-a2be13f83d06
overture_version: 2
status: held
identity_held: true
lon: -113.285053025
lat: 37.251130975
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004184.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004184.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004184
anchor:
  lon: -113.285053025
  lat: 37.251130975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000461d67e43d525cc07bc84a8226a042404ba9f00c3f525cc00af9fb2026a04240f23279b93e525cc0893abd9c23a04240b7065b913d525cc0654a35fd23a04240461d67e43d525cc07bc84a8226a04240
  bbox:
  - -113.2850983
  - 37.2510868
  - -113.2850078
  - 37.2511752
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 82004184 — Forsyth, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

c.1868 1.5-story uncoursed rubble stone house, cut-stone quoins, three-opening symmetrical facade (central door, flanking windows), steep central wall gable with second-story door (formerly to full-length porch), rear lean-to kitchen, entablature under eaves, end fireplaces/chimneys; photo p.1 viewed east facade: chimneys both ends, small stone cottage.

## Match decision

Candidate 05b7df3d nearest small trace 21.1 m, score 18.9, 55 m2; larger neighbours rejected by size; identity_held.
Anchor = footprint ring vertex-mean (-113.285053025, 37.251130975), never the NRHP point
[-113.28512179499995, 37.25135349400006]. Footprint 55.4 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: true.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.0 m. Eave 3.8/ridge 6.0 m 1.5 stories from photo vs ~8.7 m facade.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.10, identity-held)

Wall colour darkened to uncoursed rubble; windows reduced to small square
openings on all elevations; cut-stone quoins segmented/to scale; end
chimneys moved to ridge ends, dark stone, seated/smaller; rear lean-to
roof changed to shed. Identity stays HELD. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3/3.5/3/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Identity-held: cache photo/text prove the 1.5-story rubble stone cottage with central wall gable and end chimneys, but do NOT prove this 55 m2 trace (score 18.9) is that house, so identity stays HELD. Model windows are tall/large vs small square windows in photo, quoins oversize cream, chimneys inset and oversize.
footprintProblem: unsure-match
Regression check: Three-opening symmetrical facade and wall-gable door present, rear lean-to present, no floating features; X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Wall too pale vs dark uncoursed rubble; footprint identity unproven. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Identity-held: cache proves 1.5-story rubble stone cottage with central wall gable/end chimneys but does NOT prove this 55 m2 trace (score 18.9) is that house, so identity stays HELD; quoins/chimneys still oversize.
footprintProblem: unsure-match
Regression check: Stage 5 vs 3: wall darkened to rubble tone, windows smaller/square, three-opening facade and wall-gable door retained, rear lean-to present; no floating features.
Justification: Palette now closer to dark uncoursed rubble; footprint identity unproven, ships held.
