---
nrhp_ref: '73000681'
name: Iona Meetinghouse
state: idaho
county: bonneville
city: Iona
address: In Iona
gers_id: 3f04cf9a-01af-494b-bde8-10da6c66f9ab
overture_version: 2
status: finished
held_reason: null
lon: -111.9294454
lat: 43.5291454
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000681.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000681.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000681
sculpt: sculpt.py
anchor:
  lon: -111.9294454
  lat: 43.5291454
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009eabf7657afb5bc0a5564e31bdc345400e02e1f97bfb5bc0053175fcbcc34540b5e78dee7bfb5bc0054b1a48bcc345404ea37f387efb5bc01d31c4fbbbc345409036e9117efb5bc07726d98fb9c34540f67af7c77bfb5bc05f402fdcb9c3454008a1cdbb7bfb5bc03ce0151cb9c34540984ae4277afb5bc0dd05ef50b9c345409eabf7657afb5bc0a5564e31bdc34540
  bbox:
  - -111.9295789
  - 43.5290866
  - -111.9293308
  - 43.5292112
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000681 — Iona Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-3 independent judge HELD (see JUDGE.md); stage-5 fix awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

Sandstone meetinghouse built 1886/1894, T-shaped complex: earliest eastern end forms crossing with flat segment arches over windows/doors, later ell west, one large space, central stove chimney at crossing, shake roof replacing cedar shingles, massive stones/decorated flat-arched windows, basaltic lava-rock foundation, sandstone quarried near Ririe. Photo view looking southeast.

## Match decision

REJECTED nearest candidate 0 score 55.9 dist 9.1m name 'Iona City Hall' and candidate 2 'Iona Library' as wrong buildings; chosen candidate 1 score 50.0 name-sim 1.00 'Iona Meetinghouse' area 195.3m2 T-shaped outline, identity over distance (126.5m, NRHP point at civic complex). No duplicate GERS.
Anchor = footprint ring vertex-mean (-111.929445400, 43.529145400), never the NRHP point
(-111.92903529999995, 43.52796904000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 0°, front at low v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and plain dark sash/arch/Gothic windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers/crosses as documented; lettering not modelled.

Heights eave 4.4 m / total 7.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.72, 0.62, 0.48, 1], roof [0.42, 0.36, 0.3, 1], accent (dark glazing) [0.13, 0.15, 0.17, 1], texture ashlar.
Gaps: NRHP point offset from named footprint flagged; interior stove chimney modelled at crossing per text. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 judge fix

Stage-3 judge mean 3.40, footprint fit 3.5, footprintProblem none (merged recorded as too-big where applicable; cap stands, quality improved only). Pointed-arch openings replaced by plain sash with flat segmental-arch stone lintels/surrounds, dark basalt foundation bands, trim eave bands, added rear/side/ell openings. Wall colour now renders via baseColorFactor over near-white texture; accent glazing [0.10, 0.14, 0.18]; plain sash, no X/star windows. Verified no-argument run writes candidate.gltf identical to rounds/stage-5.gltf.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in cache-tranche2-8. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; too-big/unsure-match (and merged/too-small) footprints capped honestly.

Scores: 4/3/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: T-plan sandstone massing and crossing chimney read well; openings are pointed-arch where nomination/photo show flat segmental arches, and decorated stone window surrounds/foundation are simplified. Named T-shaped footprint fits despite NRHP point offset.
footprintProblem: none

Final scores: 4/3.5/3.5/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: T-plan sandstone massing, crossing chimney and flat segmental openings now read with no stage-3 regression; stone surrounds remain simplified.
footprintProblem: none
