---
nrhp_ref: '85000846'
name: Worth Hotel
state: oklahoma
county: marshall
city: Madill
address: 203 E. Main St.
gers_id: d90d6367-c734-4ee9-8062-af254892c85e
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; identity_held: merged footprint 1369.7m2 (score 39, 1.0m) is
  adjoined commercial row; hotel modelled at nomination 60x75ft on west portion; awaiting
  judge'
lon: -96.76985943
lat: 34.0913141
eave_height_m: 7.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000846.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000846.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000846
sculpt: sculpt.py
anchor:
  lon: -96.76985943
  lat: 34.0913141
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000024e6a3d6453158c04f57772cb60b414057d0b4c44a3158c0c8db0022b30b414064cc5d4b483158c0b61fdf94a80b41400e5a59ec403158c0cb4f0537ad0b4140bbb486f7413158c01609b7c6b10b4140e9746a78443158c005d20f34b00b414024e6a3d6453158c04f57772cb60b4140
  bbox:
  - -96.7701885
  - 34.0910822
  - -96.7695876
  - 34.091497
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; identity_held: merged footprint 1369.7m2 (score 39,
    1.0m) is adjoined commercial row; hotel modelled at nomination 60x75ft on west
    portion; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000846 — Worth Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: identity_held: merged footprint 1369.7m2 (score 39, 1.0m) is adjoined commercial row; hotel modelled at nomination 60x75ft on west portion; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

Worth Hotel: 2-story rectangular brick commercial, approx 60x75ft, running-bond brick, flat roof 1ft parapet, adjoined N/E by 1-story commercial rows, west facade 3 bays with three 2/2 second-story windows, ground storefront window/door combinations + central 3x9ft paneled door, vertical metal advertising sign at right of facade, south side seven 2/2 windows above, doors below with shake-roof projection. Photo: corner view, brick 2-story block with storefronts, sign, adjoining lower rows.

## Match decision

Chosen GERS `d90d6367-c734-4ee9-8062-af254892c85e` v1, score 39.0, dist 1.0 m,
area 1369.7 m², sources OpenStreetMap. score 39.0 dist 1.0m margin 39, but area 1369.7m2 vs nomination 418m2 = merged row (text says adjoined N/E); hotel sub-block at nomination dims on west end, identity_held merged.
Anchor = footprint ring vertex-mean (-96.76985943, 34.09131410), never the NRHP point
(-96.77006216099994, 34.091111056000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-24,-1.1] v[-9.15,9.15] m, u at 20°,
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs as documented;
   lettering not modelled.

5. Judge fix (stage 5): red-brick palette (was muted brown); 1ft parapet cap course. Merged row footprint unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 7.4 m / total 8.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or placeholder
noted in evidence.

## Judge reviews

# Judge review — marshall/85000846 (independent judge, ok2-0/1 tranche)

Scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: merged 1369.7 m2 adjoined commercial-row footprint vs nomination 60x75 ft / 418 m2; hotel modelled as west sub-block
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Two-story brick hotel with flat parapeted roof, west three-bay upper facade, storefront/central door below, south seven upper windows, shake-roof projection and vertical metal sign matches photo/text. Brick palette is muted brown rather than red. Regression/detail: openings regular; sign silhouette present without invented lettering, footprint extent is the defect.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Red-brick palette/parapet cap fixed; merged 1369.7m2 row footprint vs 418m2 hotel unchanged.
