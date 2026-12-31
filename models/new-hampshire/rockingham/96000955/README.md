---
nrhp_ref: 96000955
name: Elkins, John, Farmstead
state: new-hampshire
county: rockingham
city: Danville
address: 156 Beach Plain Rd.
gers_id: 96727327-0841-46cf-8f51-69a11a738a53
overture_version: 4
status: finished
held_reason: null
lon: -71.10138144705883
lat: 42.94432312352941
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000955.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000955.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000955
sculpt: sculpt.py
anchor:
  lon: -71.10138144705883
  lat: 42.94432312352941
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000f013ac167dc651c09f0436e7e0784540d8e8e62c7dc651c0dfa5d425e37845402f675b7281c651c03f52e9cce2784540d019074d81c651c058baccfade7845402903acfa81c651c076018aecde784540f939f4cc81c651c0019b1837da7845405312c8db80c651c061d1634ada7845408efc660781c651c0e113a1c7de784540b05ea0ff79c651c034ca445bdf78454027a9a7ea79c651c0a1585d3ddd784540d59c178277c651c0833fb26fdd784540cfae319e77c651c0b78ebb52e078454039e686f079c651c0fe261422e0784540f73b14057ac651c09298fb3fe2784540cd881c6c7bc651c039679f22e2784540082ea0617bc651c09f32480be1784540f013ac167dc651c09f0436e7e0784540
  bbox:
  - -71.1016833
  - 42.9441594
  - -71.1010442
  - 42.944432
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000955 — Elkins, John, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; identity_held assumptive match, see match decision. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

L-shaped connected farm: late-18c 5x2-bay 2.5-story center-chimney Federal house, clapboard, low gable asphalt, granite foundation, center entry transom, tall 9/6 sash, attic gable window pairs, west hip-roof porch; long 2-story 6-bay wing from NW corner, 2 facade doors, 6/6 sash, stove chimney; massive 2.5-story 1870s barn lateral, two large transomed barn doors symmetrical facade, clapboard, cornice/returns, small ventilator; carriage shed at right angle forming dooryard. Photos 1 front and 3 rear viewed.

## Match decision (assumptive identity_held)

Chosen GERS `96727327-0841-46cf-8f51-69a11a738a53` v4, score 30.7, dist 9.3 m,
area 592.4 m². Top candidate score 30.7, dist 9.3m, 592.4m2 merged L-shaped connected complex 53m in frame; nearest <=25m with size/form convergence to house+wing+barn+carriage shed, assumptive flagged. REJECTED 147402eb 171.6m2 south separate building. Whole farmstead modelled as footprint is the connected complex.
Anchor = footprint ring vertex-mean (-71.10138144705883, 42.94432312352941), never the NRHP point
(-71.10134033899993, 42.94422641800003).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 10°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps and documented detail;
   lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): House west porch opened up (deck, posts, rail, hip roof, no solid walls); carriage shed extended to overlap barn corner so L dooryard connects; wing fenestration regularised to documented 6-bay rhythm with 2 doors in rhythm; house shutters both floors.

## Judge reviews

# Judge review — 96000955 Elkins, John, Farmstead
Judge agent: 8747b610-6435-4fc4-a684-32b6f9d18342
Scores: M/O/F/Mat/FP = 4/3/3/4/3 = 3.4
Final scores: 4/3/3/4/3 = 3.4
Verdict: HELD
Largest discrepancy: Open up the house west porch (posts and hip roof, no solid walls) and close the carriage-shed junction onto the barn corner so the L-shaped dooryard reads as connected.
footprintProblem: merged
House, long wing, massive lateral barn and right-angle carriage shed reproduce the L-shaped connected farm and stepped heights in Section 7/Photo 1; barn ventilator is present at the right small scale.
House is correctly 5x2-bay with centre chimney and attic gable pairs, and the barn has two large lateral doors, but wing fenestration mixes five windows with two doors against the documented six-bay rhythm.
West porch is a solid-walled block with columns buried inside it, contradicting the open hip-roof porch on square posts.
White clapboard, dark asphalt roofs and house granite foundation band are right; shutters appear only on the house ground floor.
Merged 592.4m2 footprint is assumptive but form/size convergence is strong; summed model blocks overfill it and the carriage shed only corner-touches the barn.

## Re-judge after stage 5
Re-judge scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Merged assumptive footprint is overfilled by summed blocks and the carriage-shed/barn overlap is crude; rear barn/wing fenestration is generic.
footprintProblem: merged
Improvement vs prior 3.40: west porch opened up (deck, posts, rail, hip roof, no solid walls), carriage shed extended to overlap the barn corner so the L dooryard connects, wing regularised to the documented 6-bay rhythm with two doors in rhythm, shutters both floors.
No regression: house/barn/wing rhythm regular, ventilator at correct small scale.
