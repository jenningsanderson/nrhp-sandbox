---
nrhp_ref: 71000860
name: Hamblin, Jacob, House
state: utah
county: washington
city: Santa Clara
address: US 91
gers_id: e4fe1bcf-fa53-4b5a-b28b-d0cd2f5ec7b5
overture_version: 3
status: finished
identity_held: false
lon: -113.66142435
lat: 37.13373495
eave_height_m: 6.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000860.pdf
  nomination_photos: not digitized at NPS pdfhost (placeholder page)
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000860
anchor:
  lon: -113.66142435
  lat: 37.13373495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a032a3c4536a5cc07e840607209142400af7cabc556a5cc01f7ccd1720914240f8d0f4c8556a5cc08c101e6d1c9142408e0ccdd0536a5cc0ec18575c1c914240a032a3c4536a5cc07e84060720914240
  bbox:
  - -113.6614859
  - 37.133678
  - -113.6613628
  - 37.1337919
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 71000860 — Hamblin, Jacob, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1863 two-story red sandrock house built into hillside (second story entered at grade at rear), regular gabled roof with shed extension in rear, two porches running full length of house (upper porch floor sloped for fruit drying), main entrance south into hall, matched east/west rooms with fireplaces on outside walls. Photos PDF not digitized; Section 7 read, form from text.

## Match decision

Nearer candidates 0864ace8/a1d1cb03 (270/243 m2, score 32/29.5) rejected as larger neighbouring buildings; reassigned to named 'Jacob Hamblin House' candidate e4fe1bcf, 132 m2, 74.8 m from offset NRHP point, size converges with two-story stone house.
Anchor = footprint ring vertex-mean (-113.66142435, 37.13373495), never the NRHP point
[-113.66079967599995, 37.13330747900005]. Footprint 132.0 m2, sources
['OpenStreetMap', 'Microsoft ML Buildings'], name Jacob Hamblin House. Duplicate-GERS check within tranche
WA-1: chosen GERS used by this model only (asserted in builder).
Identity held: false.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture with baseColorFactor,
   trim bands/brackets/quoins/chimneys as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.6 m. Eave 6.2/ridge 8.6 m: two stories vs ~11 m width; Overture height 4.0 m ML below eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text+photos
sufficient, or noted where photos not digitized).

## Judge reviews

# Judge review
Independent critical judge (did not sculpt these models); rendered candidate.gltf at azimuths 0/90/180/270 (pipeline/render_gltf_png.py projection, rotated), compared against cache-wa1 Photos p.1 + Section 7 text and README match decision; materials scored from glTF palette/baseColorFactor (wall/trim/roof/accent only); painter-sort X/bowtie window artifacts discounted where other azimuths show regular openings.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: No digitized photo — judged on Section 7 text only, so bay counts are unverified; rear shed extension reads as a solid block and porch roofs are heavy, but two-story red sandrock massing, full-length double porches and end chimneys match the text.
footprintProblem: none
Regression check: Porches open (not solid) at all azimuths incl. 180/270, windows regular, shed roof at rear, no floating features; X marks are painter artifacts.
Justification: Category order massing/openings/features/materials/footprint-fit; pass bar mean >=3.5, no category <3, footprint >=3. Named Jacob Hamblin House footprint 132 m2; red sandrock wall (0.66,0.40,0.30) plausible. All categories meet the bar.
