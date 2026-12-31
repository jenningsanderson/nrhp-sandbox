---
nrhp_ref: '80002574'
name: Belen Hotel
state: new-mexico
county: valencia
city: Belen
address: 200 Becker Ave.
gers_id: 214cc4e7-023a-4120-921e-92778f5cc82f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.76951985
lat: 34.65999943
eave_height_m: 7.3
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002574
sculpt: sculpt.py
anchor:
  lon: -106.76951985
  lat: 34.65999943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000d4d1167c3fb15ac08ad8710d7d544140d3a0681e40b15ac019c16b3c7d54414092521a7b40b15ac09ef3aed57954414091aba28941b15ac0b08cb2237a544140a977a7f141b15ac0a075e84f765441401bdd9ca53fb15ac0c4094ca77554414015376e313fb15ac052aa8e667654414099d30a783eb15ac02bfe4a427d544140393effe23eb15ac019ef7d607d544140048761d13eb15ac0371c96067e5441401b81785d3fb15ac01f08da2e7e544140d4d1167c3fb15ac08ad8710d7d544140
  bbox:
  - -106.7696499
  - 34.6598405
  - -106.7694378
  - 34.6601008
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002574 — Belen Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1907 two-story red-brick Decorative Brick hotel, flat-roofed L-plan, chamfered corner, pilasters with corbelled tops/cornice on Becker facade + one 2nd St bay, display windows/inset door first story, round-arch double-hung upper windows grouped asymmetrically, round window, segmental-arch rear windows/doors, chimneys breaking rear cornice, 1930s stucco cinderblock rear addition, HOTEL BELEN sign. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `214cc4e7-023a-4120-921e-92778f5cc82f` v2, score 39.3, dist 0.7 m,
area 319.2 m², name 'Hotel Belen', evidence ['dist 0.7m'].
Score39.3 dist0.7, named 'Hotel Belen', 200 Becker Ave.
Anchor = footprint ring vertex-mean (-106.76951985, 34.65999943), never the NRHP point
(-106.76956024799995, 34.66000249700005).
Footprint problem: L-plan/addition in prism outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 30.25×16.46 m plan on footprint axes
   (u at 71.3°, front at +v), flat roof, eave 7.3 m / total 8.0 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: cornice, pilasters, round window, sign band, chimneys.

Heights: Eave 7.3/total 8.0m parapet two-story from photos. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Sunken fan roof + floating frame deleted: L-plan flat parapeted masses, red-brick wall factor; chamfered corner with diagonal door/arch window, pilasters, cornice, arched upper windows, display storefront, round window, HOTEL sign panel/letter bars, stucco rear addition.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Chamfered corner enlarged with door/arch as box openings on the chamfer plane; HOTEL BELEN sign panel and letters enlarged on posts; pilasters widened with corbelled tops and dentil cornice; L rear wing and stucco addition demoted in the merged footprint; stucco trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
