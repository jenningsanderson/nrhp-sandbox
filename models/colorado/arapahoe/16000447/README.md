---
nrhp_ref: 16000447
name: Key Savings and Loan Association Building
state: colorado
county: arapahoe
city: Englewood
address: 3501 S. Broadway
gers_id: 6767a674-fd96-4946-be62-8d6c7122bd83
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.98798982916666
lat: 39.652879087500004
eave_height_m: 4.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000447.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000447.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000447
sculpt: sculpt.py
anchor:
  lon: -104.98798982916666
  lat: 39.652879087500004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000ADDADA673A3F5AC04FCC7A3194D34340CAABCEC53A3F5AC0D80BAAB294D343408EECA5843B3F5AC07E92962595D343402336B3F13B3F5AC08ACA863595D34340FFA14F9A3C3F5AC07E64840195D34340F338B12C3D3F5AC090E91A7794D34340349B6CA83D3F5AC0615111A793D3434081D9F3EB3D3F5AC0FC016AC592D343401CE3D4183E3F5AC04A5D328E91D34340C2C8810D3E3F5AC0DAA7887890D34340CFA44DD53D3F5AC0FEB1B5638FD3434034283F4E3D3F5AC0F96A47718ED343407C1F589F3C3F5AC070FD05CC8DD34340882CD2C43B3F5AC0F323D97E8DD3434083E563D23A3F5AC0F928C8748DD343401EADC5023A3F5AC0C9D23DA18DD343408F0C8343393F5AC0ED04453D8ED34340F58F74BC383F5AC0BD94151E8FD343404E379A6D383F5AC02D4ABF3390D34340F51C4762383F5AC033912D2691D34340A851ED78383F5AC038D89B1892D343409C7521B1383F5AC03E1F0A0B93D34340DDD7DC2C393F5AC09708AFB893D34340D16E3EBF393F5AC0791D160F94D34340ADDADA673A3F5AC04FCC7A3194D34340
  bbox:
  - -104.9881651
  - 39.6527544
  - -104.9878164
  - 39.652991
publishable: false
footprint_problem: reassigned
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000447 — Key Savings and Loan Association Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF not digitized (text-only))

Section 7 read, Photos PDF placeholder (text-only): Sculptural Expressionist Key Savings, smooth asymmetrically flattened ovoid form atop vertically ribbed asymmetrical concrete pedestal, large oval full-height opening north glass interior, tiered flat roofs center, oval south window wedge east window.

## Match decision

explicit rejection: nearest 53m2 score29 is kiosk-scale, wrong; chosen candidate1 613m2/29.9x26m score27 dist13m named Englewood Chamber of Commerce (later occupant) size/form convergence. Flagged reassignment.
Chosen GERS `6767a674-fd96-4946-be62-8d6c7122bd83` v2, score 27.0, dist 13.0 m,
area 613 m², margin 0.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 9.40353012084961, name 'Englewood Chamber of Commerce', evidence ['dist 13.0m'].
Anchor = footprint ring vertex-mean (-104.98798982916666, 39.652879087500004), never the NRHP point [-104.98827206899995, 39.65299892100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.9×26.0 m block (u at -1.5°, front +v), ovoid roof, 2 stories.
2. Openings/features: 4 front/back bays, 3 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 4.2 m / total 9.4 m — two-story ovoid; candidate height 9.45m used total, pedestal eave 4.2.
Gaps/inference: ovoid approximated cylinder+box; oval openings as wide windows. Mapillary not used.

## Judge reviews

# Independent judge — 16000447 Key Savings and Loan Association Building (arapahoe County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text-only — Photos PDF not digitized); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 2.5/2/2.5/3/3 = 2.60
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: flattened ovoid on ribbed pedestal approximated as faceted slab on box; large oval north opening, oval south/wedge east windows absent vs text
footprintProblem: reassigned — nearest rejected, size/form convergence candidate chosen
