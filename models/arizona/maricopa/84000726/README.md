---
nrhp_ref: '84000726'
name: Laird, Hugh, House
state: arizona
county: maricopa
city: Tempe
address: 821 S. Farmer
gers_id: f340572f-1347-477c-b229-8567020744e6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.94385
lat: 33.4209085
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000726.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000726.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000726
sculpt: sculpt.py
anchor:
  lon: -111.94385
  lat: 33.4209085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000496760e465fc5bc076a565a4deb5404061a92ee065fc5bc0aa7ea5f3e1b54040e7c2482f6afc5bc04b766c04e2b54040d0807a336afc5bc0179d2cb5deb54040496760e465fc5bc076a565a4deb54040
  bbox:
  - -111.943982
  - 33.420857
  - -111.943718
  - 33.42096
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84000726 — Laird, Hugh, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c1908 neo-Colonial clapboard: main rectangular 30x25ft hipped roof, 10x15ft north extension matching clapboard with crimped gable/hip, enclosed eaves/plain fascia, double-hung sash, original pitched screen porch full front, central entry. NPS Text+Photos (photo obscured); front west to Farmer.

## Match decision

Chosen GERS `f340572f-1347-477c-b229-8567020744e6` v2, score 35.8, dist 4.2 m,
area 272.8 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. Score 35.8/4.2m margin 14.8 but footprint 24.5x11.4m/273m2 merged eastward vs documented ~9.1x7.6m+extension; modelled documented-size main+porch+north-east extension within footprint, shrink flagged identity_held for merged extent.
Anchor = footprint ring vertex-mean (-111.94385000, 33.42090850), never the NRHP point [-111.94371081799994, 33.420995944000026].

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (see sculpt.py).
2. Openings/features: flat dark strip-panel openings in regular rhythm on modelled
   walls including secondary elevations, doors/arches as documented.
3. Refinement: porches/porticos as open colonnades, dormers/chimneys seated,
   bands/parapets/signage as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): extension resized to documented 10x15ft; screen porch = low base + narrow trim-framed screened panels.

Palette WALL [0.8, 0.82, 0.74, 1] ROOF [0.4, 0.36, 0.3, 1] ACCENT dark glass, TEXTURE clapboard.
Heights eave 3.6 m / total 5.6 m from form/photo proportion.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented
rhythm. Mapillary not used — NPS text/photos (or cited survey-form substitute) sufficient.

## Judge reviews

# Judge review — 84000726 Laird, Hugh, House

Independent judge (did not sculpt this model). Evidence: nomination Section 7/description and photos in cache-az8-7 (survey-form substitute where Text is not digitized, noted in critique), candidate.gltf front and opposite renders, sculpt.py and README match/identity flags. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Renderer ignores wall texture, so materials scored from sculpt.py WALL/ROOF/TEXTURE palette; openings checked visible in renders and in sculpt.py. Pass bar: mean>=3.5, none<3, footprint>=3. Identity-held/merged/complex flags cap footprint fit as noted.

Scores: 3/3/3/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: merged 273 m2 footprint versus documented ~30x25 ft main plus 10x15 ft extension; model sits in the west part only and screen-porch glazing is oversize dark panels
footprintProblem: merged

## Critique
Hipped main block, lower north/east extension, full-front pitched screen porch, central door and clapboard palette are attempted. Roofs read shallow, extension placement/roof crimp is not legible, and the porch screen is five large dark windows rather than screened openings. Identity/footprint extent is merged, so footprint fit is capped low.

## Regression / detail check
First judge gate (stage-3 candidate, no prior committed version to regress against). Windows regular; silhouette two hips+porch present but roof junctions are messy; chimney present, no dormers/signage expected.

## Re-judge (stage-5, separate from sculptor/judge/fixer)

Evidence: cache-az8-7 nomination Section 7/photos (survey-form substitute where Text not digitized, as noted), stage-5 candidate.gltf (= rounds/stage-5.gltf) front and opposite renders, README palette/identity flags, sculpt.py openings, and stage-3 regression comparison. Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3; identity-held/merged/complex caps retained as before.

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: merged 273 m2 footprint versus documented 30x25 ft main plus 10x15 ft extension; model occupies only part of the footprint
footprintProblem: merged

### Critique
Extension is now documented 10x15 ft, main block is 30x25 ft in plan, and the full-front screen porch is a low base with narrow trim-framed screened panels rather than oversize glazing. Hipped roofs still read shallow, the extension roof crimp is not legible, and side/rear double-hung rows are inferred-regular; clapboard palette is right.

### Regression / detail check
Regression vs stage-3: improved plan/screen porch, no added unevidenced complexity; windows regular, two-hip+porch silhouette present, chimney present. Merged cap retained.
