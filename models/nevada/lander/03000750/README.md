---
nrhp_ref: 786920
name: Lander County Courthouse
state: nevada
county: lander
city: Austin
address: 122 Main St.
gers_id: f6ea89f7-adfb-43fa-a517-5fb71a7f819a
overture_version: 1
status: finished
held_reason: null
lon: -117.07056
lat: 39.49180155
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000750.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000750.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000750
sculpt: sculpt.py
anchor:
  lon: -117.07056
  lat: 39.49180155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000eb3713d385445dc0bfb10c16f3be4340f2cc70a884445dc04959d0c5f0be434005fc1a4982445dc083adc89ef3be4340fe66bd7383445dc0f90505eff5be4340eb3713d385445dc0bfb10c16f3be4340
  bbox:
  - -117.070668
  - 39.4917228
  - -117.070452
  - 39.4918803
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000750 — Lander County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1871 two-story brick Greek Revival courthouse, NE-facing, standing-seam metal front-gable roof, symmetrical five-bay front, cast-iron balcony over centered double-leaf entry with second-story door+6-light transom, 6/6 windows jack-arched taller above, circular louvered vent + flagpole in front gable, corbelled brick tympanum band, inscription below gable, six interior brick chimneys (2 each SE/SW/NW), granite foundation. Photos 1-2 viewed.

## Match decision

Chosen GERS `f6ea89f7-adfb-43fa-a517-5fb71a7f819a` v1, score 90.0, dist 0.0 m,
area 156.6 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 56.9 over 299.5m2 neighbour; 9.9x15.7m rectangle fits five-bay front/deep plan.
Anchor = footprint ring vertex-mean (-117.07056, 39.49180155), never the NRHP point
(-117.07058134799996, 39.49183579700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9×15.7 m block on footprint axes
   (u at -51.9°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.2 m / total 9.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 03000750 Lander County Courthouse

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: Balcony, inscription band and flagpole are simplified slabs/rail; chimney placement is symmetric side+rear rather than the documented 2 each on SE/SW/NW elevations.
footprintProblem: none

## Assessment
Five-bay front with centered entry and upper door, taller upper 6/6 rhythm, circular gable vent, corbel band, six chimneys and front-gable metal roof all read against Photos 1-2; side bays are regular (5 per floor).

## Regression / detail checks
Window regularity: regular rectangular bays, no overlapping/irregular openings. Silhouette: flagpole and vent present, no spurious spire/dormer; balcony does not overcomplicate the facade.

## Fix instructions
Optional: shift chimneys to SE/SW/NW pairs, add cast-iron balcony brackets and jack-arch heads.
