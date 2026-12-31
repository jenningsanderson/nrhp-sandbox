---
nrhp_ref: 80002469
name: Nevada-California-Oregon Railroad Depot
state: nevada
county: washoe
city: Reno
address: 325 E. 4th St.
gers_id: 52389c69-5663-466e-a68c-11990bba15e2
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -119.8095523125
lat: 39.53108799375
eave_height_m: 7.2
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002469
anchor:
  lon: -119.8095523125
  lat: 39.53108799375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000073ac414ecef35dc074cd89e2fac34340ea9788b7cef35dc084a2d4b9fdc343403119d874cef35dc0cc9651d1fdc343403dc4f5decef35dc0c429ceac00c44340b25eb12bd2f35dc0483c3487ffc343407d34e6bfd1f35dc0c0eecfa0fcc34340d6db0b71d1f35dc0f0a07ebcfcc34340a1b14005d1f35dc0d49343d5f9c34340f4f4b63ed1f35dc0df9d21c1f9c343407d0970d5d0f35dc06488adeaf6c34340e35e4f2ad0f35dc0abaa3c26f7c34340486c770fd0f35dc05e83bef4f6c343409c42f861cef35dc0dbb80f8af7c34340086c184fcef35dc09953b8d4f7c343400e8bac90cdf35dc08772fd16f8c343400e15e3fccdf35dc0383f0ffffac3434073ac414ecef35dc074cd89e2fac34340
  bbox:
  - -119.8097028
  - 39.5309728
  - -119.8094217
  - 39.5312706
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 75339d11-5fa8-4845-b86f-eff7e85d0fd3
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80002469 — Nevada-California-Oregon Railroad Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1910 two-story red brick depot, low-pitch hip roof in red Spanish tile, wide eaves on large paired wooden brackets, shed dormers front/sides, Roman arches at lower door/window openings, concrete quoins/keystones/imposts/sills, curvilinear mission gable at front entrance (Section 7; photo looking NE).

Cache: `cache-tranche2-5b/80002469-Text.pdf`, `80002469-Photos.pdf`, `80002469-summary.txt`
(Section 7 extract), photo p.1 viewed on contact sheet.

## Match decision

ACCEPT top: score 40.4, 24.6 m, name-sim 1.00, 508 m2. Anchor = footprint ring vertex-mean (-119.8095523, 39.5310880),
never the NRHP point. Footprint 508 m2, score 40.4, dist 24.6 m,
Overture name 'Nevada-California-Oregon Railroad Depot', sources ['OpenStreetMap', 'Microsoft ML Buildings'].

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof form per evidence above.
2. Openings/features: 5 front bays, 4 side/rear bays, 2 floor(s),
   arch openings, features ['dormers3', 'bands', 'quoins', 'steps'].
3. Materials/refinement: palette/texture (brick), cornice/string bands,
   quoins/brackets/sign band as documented; lettering not modelled.

Heights: eave 7.2 m, total 9.6 m, from Section 7 story
count/dimensions and photo proportion; Overture ML height 6.3850274085998535 checked.
Gaps/inference labelled in sculpt.py docstring; unseen elevations follow
documented bay rhythm. No Mapillary used.

## Judge reviews

Pending independent judge. See `JUDGE.md`.

## Stage-5 fix (fix agent 5772031a-b432-4d3e-9e80-e8765ca1ca58)

Judge scores (stage-3, massing/openings/features/materials/footprint): 3/3/2.5/3.5/2.5 = 2.90 HELD. Largest discrepancy: Mission curvilinear entrance gable absent; gable dormers front only, arches on both floors, brackets front only.
Fix: Mission gable + disc at entrance, shed dormers front+sides, Roman arches lower/rect upper, paired brackets 3 eaves, concrete quoins kept.
Regression check vs stage-3 in JUDGE.md. Candidate = rounds/stage-5.gltf; verdict stays HELD pending independent re-judge (fix agent did not re-judge own fix).
