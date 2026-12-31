---
nrhp_ref: '05001502'
name: First Methodist Episcopal Church of Glendale Sanctuary
state: arizona
county: maricopa
city: Glendale
address: 7102 N. 58th Dr.
gers_id: 0a3c2ead-b006-4a71-8f62-050d1a4ec1f0
overture_version: 1
status: held
held_reason: identity_held reassigned from admin wing by name/dimensions
lon: -112.18523872
lat: 33.54022546
eave_height_m: 7.0
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001502
sculpt: sculpt.py
anchor:
  lon: -112.18523872
  lat: 33.54022546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000050c8cedbd80b5cc0326c393c29c5404023658ba4dd0b5cc0fdb49b2a29c540400607c5a0dd0b5cc07ce8274124c54040ee6b6e96dc0b5cc011a8fe4124c540404e8bb097dc0b5cc023f94a2025c5404043d25dc8d90b5cc01df45b2a25c54040e4b21bc7d90b5cc0a667d54224c54040a9cb18d5d80b5cc0d0e6824424c5404050c8cedbd80b5cc0326c393c29c54040
  bbox:
  - -112.185403
  - 33.5401689
  - -112.1851094
  - 33.5403209
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: identity_held reassigned from admin wing by name/dimensions
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001502 — First Methodist Episcopal Church of Glendale Sanctuary

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1928-29 Gothic Revival sanctuary approx 46x86ft, front gable east, projected Gothic entry, rose window, castellated bell tower approx 50ft at NE, seven-bay sides with buttresses/lancets, brick clinker accents cast stone. Photo 1 viewed.

## Match decision

Chosen GERS `0a3c2ead-b006-4a71-8f62-050d1a4ec1f0` v1, score 55.3, dist 7.2 m,
area 404.6 m², margin vs next listed candidate -48.0.
point-in south footprint is administration wing; north footprint named exactly, 405m2/11.4m and 27x17m fits sanctuary dimensions north of admin; identity_held reassignment.
Anchor = footprint ring vertex-mean (-112.18523872, 33.54022546), never the NRHP point
(-112.18520306399995, 33.54011148700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

Heights eave 7.0 m / total 15.0 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.5, 0.28, 0.22, 1], roof [0.42, 0.42, 0.44, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture brick. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 05001502 First Methodist Episcopal Church of Glendale Sanctuary

Scores: 4/3.5/4/3.5/3 = 3.60
Verdict: PASS
Largest discrepancy: castellated bell tower capped with plain gable; rose window partly obscured by entry gable
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Gothic Revival sanctuary is immediately legible: front gable, projected Gothic entry, rose disc, NE bell tower with cross, seven-bay lancet rhythm and buttress strips. Openings bowtie but regular and tall. Palette from sculpt.py/README: brick/clinker walls, grey roof, dark glass; cast-stone trim as pale band/cross.

Regression/detail: no floating openings, buttresses attached, no accent-black band/chimney misuse, no unevidenced chimney/dormer/signage, cross is documented church feature not a spire/statue confusion. Footprint capped at 3: reassigned from point-in admin wing to named north sanctuary footprint (404.6 m2, 7.2 m), identity_held.
