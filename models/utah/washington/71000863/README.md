---
nrhp_ref: 71000863
name: Young, Brigham, Winter Home and Office
state: utah
county: washington
city: St. George
address: Corner of 200 North and 100 West
gers_id: 85869d2b-82ac-41a6-8df4-8a2bac8adb1e
overture_version: 1
status: finished
identity_held: false
lon: -113.58481437500001
lat: 37.1113857125
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000863.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000863.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000863
anchor:
  lon: -113.58481437500001
  lat: 37.1113857125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fe26b9686d655cc00749fa0f448e42406e4cf49e6f655cc0b44a9f0c448e42401a4e999b6f655cc05de96b4c3e8e4240515326906d655cc01c28f04e3e8e4240b07268916d655cc0808b0409408e4240bd546ccc6b655cc03eca880b408e424046f35bcf6b655cc0a17d5127458e424092e68f696d655cc0e33ecd24458e4240fe26b9686d655cc00749fa0f448e4240
  bbox:
  - -113.5849378
  - 37.1112762
  - -113.5847045
  - 37.1114854
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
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

# 71000863 — Young, Brigham, Winter Home and Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1874 two-story beige adobe-brick winter home, gabled wood-shingle roofs, bracketed cornices, front entrance north, fireplaces at north/south gables and wing junction; small one-room office east of home 18'6 x 22'6 ft, stuccoed adobe on sandstone foundation, red brick chimney at south end of gable ridge; photo p.1 viewed looking south: double porches across front and wrapping east side, office left (east).

## Match decision

Candidate 85869d2b score 39.4, 0.6 m, 377 m2 L-trace incl. home+office, margin 28.6; accepted.
Anchor = footprint ring vertex-mean (-113.58481437500001, 37.1113857125), never the NRHP point
[-113.58488275299999, 37.11145699900004]. Footprint 376.8 m2, sources
['OpenStreetMap'], name None. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.2 m. Eave 6.6/ridge 9.2 m two stories from photo vs ~20 m combined width.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Stage 5 fix (independent fix round; judge HELD 3.40)

Home front wall set back so double porches are open space: full-width front
double porch plus east wrap both levels, columns/rails/roof slabs; denser
front/east bay rhythm; office distinguished as stuccoed trim on dark
sandstone foundation with red (roof-red) brick chimney seated in ridge;
home chimneys smaller/seated incl. wing-junction chimney; bracketed cornice
on three sides. FOOTPRINTS unchanged.

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90/180/270 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Double porches across the front and wrapping the east side (photo p.1) are only shallow/partial at az180/270 and absent on other faces; balcony railing and bracketed cornice barely read, office/home distinction weak.
footprintProblem: none
Regression check: Windows regular but sparse, roofs read hip-ended vs documented gables, one chimney oversize dark; porches that exist are open, no floating features.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. 377 m2 L-trace incl. home+office accepted; beige adobe wall plausible, red office chimney not distinguished. Fails the bar and/or identity/footprint gate as stated above; ships held with quality noted.

## Re-judge (stage 5)
Independent re-judge (did not sculpt/judge/fix stage 5); rendered rounds/stage-5.gltf at azimuths 0/90 (plus 180/270 where front not visible) using pipeline/render_gltf_png.py projection, compared cache-wa1 Photos p.1 + Section 7 text and prior JUDGE.md; stage-3 az0 regression render; materials from glTF palette/baseColorFactor (wall/trim/roof/accent); painter-sort X/bowtie artifacts discounted where other azimuths show regular openings.
Re-judge scores: 4/3.5/4/3.5/3.5 = 3.70
Verdict: PASS
Largest discrepancy: Office/home distinction and bracketed cornice still simplified; windows sparse on rear elevations.
footprintProblem: none
Regression check: Stage 5 vs 3: double porches across front and wrapping east side now open with railings/columns (az90), gable roofs read; no floating features.
Justification: 377 m2 L-trace incl. home+office accepted; beige adobe palette plausible. Meets pass bar.
