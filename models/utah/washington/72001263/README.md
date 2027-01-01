---
nrhp_ref: 72001263
name: Deseret Telegraph and Post Office
state: utah
county: washington
city: Rockville
address: On UT 15
gers_id: b003b4e2-bb9a-4837-b727-b195c2575d8a
overture_version: 1
status: finished
identity_held: false
lon: -113.0435947
lat: 37.16083895
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72001263.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72001263.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72001263
anchor:
  lon: -113.0435947
  lat: 37.16083895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004c9efc27c9425cc08f67e1fc9794424068c5dc5acb425cc08f67e1fc9794424068c5dc5acb425cc0bac4ecc0949442404c9efc27c9425cc0bac4ecc0949442404c9efc27c9425cc08f67e1fc97944240
  bbox:
  - -113.0436618
  - 37.1607896
  - -113.0435276
  - 37.1608883
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 3dc04bd0-ecbc-4b32-a012-3dbc9a076705
  judge_agent: 850991e6-5afc-4245-876e-050fcf9fc9c6 (respawn; first errored on restart,
    nothing written)
  fix_agent: 373c1226-f71c-4e6a-a6ca-8e0dbb0e9c8d
  rejudge_agent: f614637a-433b-43bb-907c-8bb6a19514a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: null
---

# 72001263 — Deseret Telegraph and Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1864 rectangular red sandstone rock house with gabled roof; small frame clapboard telegraph/post office c.1870s attached at west end, about 19x12 ft, shed-type roof; frame shed at rear of rock house; photo p.1 viewed: stone wall left, wood office front with door + window and DESERET TELEGRAPH sign, front looking south (facade north).

## Match decision

Candidate b003b4e2 point-in-footprint, score 90.0, 130 m2 incl. house+office; accepted.
Anchor = footprint ring vertex-mean (-113.0435947, 37.16083895), never the NRHP point
[-113.04355550799994, 37.16081153400006]. Footprint 129.9 m2, sources
['OpenStreetMap'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 6.4 m. House eave 4.6/ridge 6.4, office shed to 4.2 m from photo vs 11.9 m combined width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.00)

Frame clapboard office in cream trim with horizontal siding shadow lines vs
red sandstone rock house in wall material; office roof changed to documented
shed roof sloping to front; dark sign band; rear frame shed added in trim
with shed roof; chimney smaller/seated. Lettering not modelled.
FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90/180/270 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3/3/2.5/2.5/4 = 3.00
Verdict: HELD
Largest discrepancy: Frame clapboard telegraph office is modelled in the same red-brown wall material as the stone rock house, so the documented stone/wood distinction and DESERET TELEGRAPH front do not read; both roofs read hip-like instead of house gable + office shed roof.
footprintProblem: none
Regression check: Office door+window front present at az180, windows sparse but regular, chimney oversize; no floating features. Sign lettering absent.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Point-in-footprint 130 m2 incl. house+office fits; single wall palette (0.70,0.48,0.36) cannot express clapboard vs sandstone. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Rear shed-roof planes overshoot/messy at az0/270 and DESERET TELEGRAPH lettering absent; openings sparse.
footprintProblem: none
Regression check: Stage 5 vs 3: frame office now cream clapboard-striped with shed roof, door+window front (az180), distinct from red sandstone gabled rock house; no floating features at front.
Justification: Point-in-footprint 130 m2 incl. house+office fits; stone/wood material distinction now reads. Meets pass bar.
