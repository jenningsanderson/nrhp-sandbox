---
nrhp_ref: 786924
name: Austin City Hall
state: nevada
county: lander
city: Austin
address: 90 South St.
gers_id: 98359306-57c5-49bd-90a0-9630c911022b
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -117.07171835
lat: 39.492515775
eave_height_m: 6.8
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000754
sculpt: sculpt.py
anchor:
  lon: -117.07171835
  lat: 39.492515775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000053c5f94097445dc090b52b9908bf4340bff451a195445dc030bb270f0bbf4340a11d26d096445dc0d60dcaea0cbf434035eecd6f98445dc0a148f7730abf434053c5f94097445dc090b52b9908bf4340
  bbox:
  - -117.071804
  - 39.4924499
  - -117.0716327
  - 39.4925817
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: 0bac3fe3-caab-4311-83b3-87f77c82dec6
  rejudge_agent: da7eafb2-b058-4bc3-8bfe-c4caba2b90d2
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000754 — Austin City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; additions simplified. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1866 two-story American-bond brick city hall, NE-facing into slope, granite foundation, metal front-gable roof, two-bay front (entry + 6/2 window below, two tall 6/6 above), wall steps back above first story, small barred jail vents SE side, wooden flagpole at front gable, two-story metal-sided frame side addition ca1904 NW + upper rear shed addition. Photos 1-3 viewed.

## Match decision

Chosen GERS `98359306-57c5-49bd-90a0-9630c911022b` v1, score 52.5, dist 4.9 m,
area 105.4 m², sources OpenStreetMap. score 52.5 name-sim0.70 dist4.9m margin27.7; 8.8x11.9m main block, additions modelled as side/rear wings within/adjacent footprint axes.
Anchor = footprint ring vertex-mean (-117.07171835, 39.492515775), never the NRHP point
(-117.07162864299994, 39.49246590200005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.8×11.9 m block on footprint axes
   (u at -45.7°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.8 m / total 9.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix round (re-judge pending; front-matter quality unchanged): footprint is main-block-only (8.8x11.9 m = 105.4 m2), so documented additions were reduced rather than falsely fitted inside it — side addition 3.6->2.4 m wide and shortened, rear addition 2.6->1.65 m deep and grounded to 0 m (was floating from 3.4 m) — with Photo 3 openings added (side: three small upper windows, lower door/window, dark glass on pale metal siding; rear: two horizontal upper windows, lower door) and shed roofs re-sloped to the reduced volumes. Regression vs stage 3: front two-bay and side/jail-vent rhythm unchanged and regular, flagpole/chimney silhouette unchanged, no invented dormers.

## Judge reviews

# Judge review — 03000754 Austin City Hall

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Side (3.6 m) and rear additions project well outside the 105.4 m2 footprint that the main block alone fills, and the rear addition floats from 3.4 m with shed roofs that do not match Photo 3's addition massing.
footprintProblem: wrong-shape

## Assessment
Two-bay front (entry + window below, two tall windows above), three side windows, small jail vents, wall step-back band and very tall front flagpole are correct; addition openings are sparse/invented.

## Regression / detail checks
Window regularity: front and side windows regular; jail vents correctly small. Silhouette: flagpole correctly dominant, single rear chimney; no spurious dormers.

## Fix instructions
Reconcile additions with footprint/photo 3 (reduce or re-root side/rear wings, ground the rear addition), add addition windows/doors per photo.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Compared multi-view candidate render vs stage-3, nomination Section 7 and photo sheet (cache-tranche1-2), and sculpt palette/dimensions. Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Documented side/rear additions still project outside the 105.4 m2 main-block-only footprint (reduced to 2.4 m / 1.65 m), and the rear addition is grounded full-height where Section 7 places it at second-story level across the rear; addition massing is therefore neither footprint-true nor Photo 3-true.
footprintProblem: wrong-shape

Assessment: Two-bay brick front (entry + 6/2 below, two tall 6/6 above), wall step-back band, three southeast upper windows, small barred jail vents, front-gable flagpole and chimney are correct. Photo 3 addition openings now present (side three small upper windows + lower door/window, rear two horizontal upper windows + door) with dark glass on pale metal siding; brick/metal-roof palette correct.
Regression/detail check vs stage-3: front and side/jail-vent rhythm unchanged and regular, flagpole/chimney silhouette unchanged, no invented dormers; reduced/grounded additions remove the floating rear volume without irregular openings.
