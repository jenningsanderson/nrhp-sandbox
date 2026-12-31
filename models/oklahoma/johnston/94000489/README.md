---
nrhp_ref: '94000489'
name: Tishomingo Armory
state: oklahoma
county: johnston
city: Tishomingo
address: 500 E. 24th St.
gers_id: a0b2dd22-0527-41b2-8098-eddfaf9a74e9
overture_version: 4
status: finished
held_reason: null
lon: -96.67612656
lat: 34.22289461
eave_height_m: 6.5
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000489
sculpt: sculpt.py
anchor:
  lon: -96.67612656
  lat: 34.22289461
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000040529f3f482b58c023b9a1ce811c41401a4a928c412b58c0e1c913ad811c414002f1ba7e412b58c084a8b173891c4140ea077591422b58c00126ba78891c4140198c1189422b58c05e4a5d328e1c4140c4ee3b86472b58c03afeb04a8e1c4140292a768f472b58c0b4fe3b47891c41401c1dfc69482b58c09cbc6d4b891c414082583673482b58c010b80952841c41408e34023b482b58c07bf83251841c414040529f3f482b58c023b9a1ce811c4140
  bbox:
  - -96.676297
  - 34.2227074
  - -96.6758725
  - 34.2230924
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000489 — Tishomingo Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; barrel roof approximated with shallow gable; photos PDF is placeholder, text-only evidence. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1935-36 WPA Tishomingo Armory: single-story rusticated coursed variegated sandstone, 126x140ft broad-T, barrel-roofed drill hall south (axis E-W) + smaller flat-roofed admin section north centered facing E 24th St, castellated facade, pedimented pilasters, elongated steel hopper 3/6 windows with concrete sills, centered projecting portal with stepped parapet extending above roofline, overhead door + grouped windows on side elevations, rolled asphalt roofs, concrete coping. Photos PDF not digitized (placeholder); Section 7 text read.

## Match decision

Chosen GERS `a0b2dd22-0527-41b2-8098-eddfaf9a74e9` v4, score 90.0, dist 0.0 m,
area 1451.1 m², sources Microsoft ML Buildings. score 90 point-in-footprint area 1451.1m2 vs nomination 1638m2 broad-T; footprint 39x42.6m matches 126x140ft.
Anchor = footprint ring vertex-mean (-96.67612656, 34.22289461), never the NRHP point
(-96.67607545799996, 34.22282294400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-19.5,19.5] v[-21,21] m, u at 0°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

Heights eave 6.5 m / total 9.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — johnston/94000489 (independent judge, ok2-0/1 tranche)

Scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: barrel-roofed drill hall approximated with a shallow gable (text-only evidence, photos placeholder)
footprintProblem: none

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Broad-T plan at nomination footprint scale, flat-roofed admin north, castellated/stepped projecting portal, pedimented pilasters, elongated grouped windows, overhead-door block and variegated sandstone palette follow Section 7. Regression/detail: window groups regular; barrel-vs-gable silhouette explicitly flagged, no invented chimneys/signage.
