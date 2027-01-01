---
nrhp_ref: 97001419
name: Phillips, Harry and Lilly, House
state: colorado
county: mesa
city: Fruita
address: 798 N. Mesa St.
gers_id: f48da517-6019-4150-a8cb-54390d6c8063
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.73335039375
lat: 39.172575306249996
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001419.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001419.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001419
sculpt: sculpt.py
anchor:
  lon: -108.73335039375
  lat: 39.172575306249996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000024BAE62F12E5BC013B12DA8149643401B6E765AED2E5BC05572A9A514964340510E0B5AED2E5BC0F5C594FE149643404B23C1AFEC2E5BC0F5C594FE1496434081C355AFEC2E5BC041295AB9179643401036864AED2E5BC0D6E830BA179643401036864AED2E5BC0D644550218964340151E34BBEE2E5BC06B042C0318964340151E34BBEE2E5BC05F56725F18964340083FCCB9EF2E5BC0F415496018964340083FCCB9EF2E5BC047B87F1B1896434019315816F12E5BC0DC77561C18964340E490C316F12E5BC0593D169117964340AE635C71F12E5BC0593D16911796434079C3C771F12E5BC09B32DC251696434037EB4262F12E5BC09B32DC2516964340024BAE62F12E5BC013B12DA814964340
  bbox:
  - -108.7334866
  - 39.1725051
  - -108.7331961
  - 39.1726189
publishable: false
footprint_problem: oversize
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001419 — Phillips, Harry and Lilly, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Section 7 + Photo 1 viewed: Phillips two-story ornamental rockfaced concrete block 52x22ft intersecting gables central hip, hipped wraparound porch south diagonal corners stairs, bay protrusions gabled diamond lead glass, six gables returns boxed eaves corbelled brick chimney.

## Match decision

assumptive nearest score28 dist12m 283m2 oversize incl porch; flagged.
Chosen GERS `f48da517-6019-4150-a8cb-54390d6c8063` v2, score 27.7, dist 12.3 m,
area 283 m², margin 3.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 3.823258638381958, name None, evidence ['dist 12.3m'].
Anchor = footprint ring vertex-mean (-108.73335039375, 39.172575306249996), never the NRHP point [-108.73344300599996, 39.17239501600005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 25.1×12.6 m block (u at -0.1°, front +v), hip roof, 2 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 6.8 m / total 10.2 m — Overture 3.82m below eave; form/photo.
Gaps/inference: unseen elevations follow documented rhythm; lettering/signage not modelled. Mapillary not used.

## Judge reviews

# Independent judge — 97001419 Phillips, Harry and Lilly, House (mesa County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/3/2/3.5/2.5 = 2.70
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: intersecting gables/central hip and wraparound porch absent in oversize hip block; dormers token, diamond lead glass missing
footprintProblem: oversize — assumptive match
