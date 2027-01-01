---
nrhp_ref: '86000743'
name: Lanier County Auditorium and Grammar School
state: georgia
county: lanier
city: Lakeland
address: E. Church Ave.
gers_id: 2fa3d027-7b5f-419f-9f8c-c960a70729dd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; auditorium modelled, grammar school not modelled
lon: -83.07208968
lat: 31.0430188
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000743.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000743.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000743
sculpt: sculpt.py
anchor:
  lon: -83.07208968
  lat: 31.0430188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e4abd3379fc454c05962afc10c0b3f4044728d2a9ec454c00ac7e2edf70a3f40c3e4fc039bc454c098d7b6cdf90a3f402d7eae119cc454c0e77283a10e0b3f40e4abd3379fc454c05962afc10c0b3f40
  bbox:
  - -83.0722179
  - 31.0428456
  - -83.0719614
  - 31.043192
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; auditorium modelled, grammar school not modelled
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000743 — Lanier County Auditorium and Grammar School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1925 Lloyd Greer; two separate one-story brick-and-concrete buildings over raised basements, arched keystoned recessed entries, modified hipped roofs, concrete keystones/quoins/wall below window level, gablets, original chimneys, grouped windows under wide eaves. Photos 1-15 viewed: photo 1 overview grammar left/auditorium right facing NW; photo 8 auditorium front facing NW (central arched gablet entry, grouped windows, quoins, raised light basement, chimneys at end). Matched footprint is the eastern/right building = auditorium; grammar school (second contributing building) NOT modelled - one model per matched GERS.

## Match decision

Chosen GERS `2fa3d027-7b5f-419f-9f8c-c960a70729dd` v2, score 90.0, dist 0.0 m,
area 663.5 m², sources OpenStreetMap, Microsoft ML Buildings. score 90.0 point-in-footprint, margin 65.4; 18.6x35.7m. Identity: auditorium by overview position (right/east); identity_held flag for which-of-two naming.
Anchor = footprint ring vertex-mean (-83.07208968, 31.0430188), never the NRHP point (-83.07216433999997, 31.042949855000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): rear elevation made tall/blank per auditorium photo 10 (grouped rear windows removed, two small high windows kept, basement windows kept); roof overhang 0.7->0.45m. Largest-discrepancy remainder NOT fixable here: grammar school is a second contributing building on a separate footprint/GERS not assigned to this model, so one-of-several completeness/identity remains held for re-judge/coordinator. Front grouped rhythm unchanged.

Heights eave 5.6 m / total 8.0 m. Eave 5.6m/total 8.0m from raised-basement one-story form + photo proportion; Overture height 4.30m noted. Chimneys to 9.2m.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 86000743 Lanier County Auditorium and Grammar School

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 4/3/3/3/3 = 3.2
Verdict: HELD
Largest discrepancy: only one of the two contributing buildings is modelled and auditorium-vs-grammar identity rests on overview position; uniform grouped windows also contradict the auditorium's tall blank rear wall in photo 10
footprintProblem: one-of-several

Section 7 + photos 1,8-10 viewed. Raised concrete basement, central arched/keystoned gablet entry on the long front, grouped windows, concrete quoins, wide-eaved modified hip and chimneys read well. However the nomination is two buildings; this ships one footprint only, so completeness/identity is held. Roof overhang is heavy and swallows the eave line in render; rear elevation should be much blanker/taller for an auditorium. Regression/detail: window rhythm regular, chimneys present, no signage modelled (documented entry lettering omitted, acceptable).
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 3/3/3/3/3 = 3.0
Verdict: HELD
Largest discrepancy: only one of the two contributing buildings (auditorium) is modelled; the grammar school on its separate footprint is missing and auditorium-vs-grammar identity rests on overview position
footprintProblem: one-of-several

Stage-5 verified: rear elevation now tall/blank per auditorium Photo 10 (grouped rear windows removed, two small high windows and basement windows kept), roof overhang reduced. Raised light basement, grouped front windows, quoins, keystoned arched entry/gablet and original chimneys present; identity as eastern/right building in Photo 1 overview is reasonable (score 90.0 point-in-footprint) so no leaveOffMap, but completeness is inherently held until coordinator assigns the grammar-school footprint. Roof still reads as one oversized modified hip swallowing the gablet, brick pale, grouped panes oversized. Regression vs stage-3: front rhythm unchanged, no irregular windows, chimney count checked, no signage invented.
