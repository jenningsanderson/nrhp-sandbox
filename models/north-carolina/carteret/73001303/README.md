---
nrhp_ref: '73001303'
name: Henry, Jacob, House
state: north-carolina
county: carteret
city: Beaufort
address: 229 Front St.
gers_id: 827230e2-3725-4bd1-bee4-64d9e2ab1b4d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; merged 712m2 footprint; house modelled at documented scale
  on anchor, exact position within polygon unverified
lon: -76.66726637
lat: 34.71815275
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001303.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001303.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001303
  nara_nomination: https://catalog.archives.gov/medialz/electronic-records/rg-079/NPS_NC/73001303.pdf
sculpt: sculpt.py
anchor:
  lon: -76.66726637
  lat: 34.71815275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c823b891b22a53c00ad80e46ec5b41403e062b4eb52a53c074266daaee5b4140ebabab02b52a53c03eb14e95ef5b4140a86e2efeb62a53c06153e751f15b41403c84f1d3b82a53c093a7aca6eb5b41407b8670ccb22a53c08ac91b60e65b414076e3dd91b12a53c0c45f9335ea5b41401c7e37ddb22a53c0404d2d5beb5b4140c823b891b22a53c00ad80e46ec5b4140
  bbox:
  - -76.667531
  - 34.717968
  - -76.667088
  - 34.718302
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; merged 712m2 footprint; house modelled at documented scale
    on anchor, exact position within polygon unverified
  sculptor_agent: d7f5be31-484a-474f-b514-fe9e02babc5d S2
  judge_agent: 12d297a4-f9c3-4c1a-bafb-d5e834fc749b J2 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001303 — Henry, Jacob, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1794 Federal frame house, two stories + finished attic, high ballast-stone foundation, beaded weatherboards, wooden-shake gable roof continuous in five planes extending over two-story shed-roof front (southwest) porch, Doric columns first level / Tuscan above with turned balusters, undercut modillion cornice; four bays wide x four deep (originally two deep + rear shed, later enclosed + one-story rear shed); exterior end chimney stuccoed brick NW, later interior end chimney SE; front fenestration altered, second-level porch door; attic dormers (later account). NPS PDFs not digitized; NARA nomination PDF Section 7 read.
Evidence quality: NARA nomination text (NPS not digitized); no photos viewed. Mapillary not used.

## Match decision

Chosen GERS `827230e2-3725-4bd1-bee4-64d9e2ab1b4d` v4, score 29.1, dist 10.9 m,
area 712.5 m², sources Microsoft ML Buildings.
score 29.1 (<34), nearest 10.9 m, area 712.5 m2 irregular ML polygon — far larger than a 4x4-bay house, evidently merged with adjacent Front St buildings (Maritime Museum block); Front Street Grill (870 m2, 43 m, south side) and 570/327 m2 rectangles rejected by side/size. No single-house footprint exists in candidates; house modelled at documented 4x4-bay scale centred on footprint anchor, identity/footprint held.
Anchor = footprint ring vertex-mean (-76.66726637, 34.71815275), never the NRHP point
(-76.66743814599994, 34.71797701600008).
Identity held: merged 712m2 footprint; house modelled at documented scale on anchor, exact position within polygon unverified.

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at 152.2°, 13.0×12.0 m frame), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence above.
3. Refinement: porches/columns/bands/chimneys/dormers as documented; lettering not modelled.

Heights eave 6.6 m / total 9.8 m inferred from documented storey
count and form (Overture height: 5.4403181076049805). Palette WALL [0.92, 0.9, 0.85, 1],
ROOF [0.42, 0.38, 0.33, 1], ACCENT [0.55, 0.5, 0.45, 1], texture wood.
Gaps/inference flagged in held_reason, match decision and sculpt.py comments;
unseen elevations follow the documented rhythm.

## Judge reviews

# Judge review — carteret/73001303 (independent judge J2, tranche 3; did not sculpt)

Evidence basis: sculptor README/cache in cache-t3-s2 (NPS mostly not-digitized placeholders; substitute NC HPO/NARA/AHGS/SAH text as cited there; Brinegar NPS text+photo), sculpt.py inspection, and render of candidate.gltf via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean >= 3.5, none < 3, footprint >= 3.

Scores: 3.5/3/4/4/1.5 = 3.2
Verdict: HELD
Largest discrepancy: 712.5 m2 merged ML polygon is far larger than the 4x4-bay house; model sits at documented scale on the polygon anchor with exact position within the Maritime Museum block unverified.
footprintProblem: too-big

## Critique
Massing/roof: two stories + attic under gable with continuous shed plane over two-story front porch and rear shed captures the Federal form; three front dormers rest only on a later account and puncture the documented five-plane roof. Openings: four-bay rhythm both levels, but front lower door at t=0.38 overlaps a lower window at the same t — a plain defect; side elevations uniformly 4x2. Features: two-tier porch with six columns/level, rails, ballast-stone foundation band, NW exterior + SE interior chimneys present; Doric/Tuscan distinction and modillion cornice absent. Materials: white beaded weatherboard, shake-brown roof, stuccoed chimneys well judged. Footprint: score 29.1, merged polygon — publishable only as flagged, position unproven.

## Regression / detail check
Regression/detail: dormers are added complexity on weak evidence; window grid otherwise regular apart from door/window overlap. Fix overlap and either document or drop dormers; rematch search for a single-house footprint is the real fix.
