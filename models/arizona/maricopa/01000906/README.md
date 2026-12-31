---
nrhp_ref: 01000906
name: Lehi School
state: arizona
county: maricopa
city: Mesa
address: 2345 No. Home
gers_id: 213c0b12-1151-48ce-9921-8f69b2b61f36
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.81312971
lat: 33.45847546
eave_height_m: 5.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000906.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000906.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000906
sculpt: sculpt.py
anchor:
  lon: -111.81312971
  lat: 33.45847546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001900000072ad516a0af45bc06224c511b5ba40407d55d39a0bf45bc0f7e39b12b5ba40407d55d39a0bf45bc0049ec59cb1ba40402a6e81a90bf45bc0049ec59cb1ba4040f4cdeca90bf45bc082d94ea5b0ba4040a12bb6ee0bf45bc0179925a6b0ba40406b8b21ef0bf45bc0e215d22bafba4040fae9e4b10bf45bc04d56fb2aafba4040c44950b20bf45bc0594c6c3eaeba4040b3f5679a0bf45bc0594c6c3eaeba4040a7d4809c0bf45bc0e02efb75a7ba40401eaff6660af45bc0b6af4d74a7ba4040e90e62670af45bc0b6251708a7ba40407ed1d4a109f45bc022664007a7ba40407ed1d4a109f45bc0c8ec2c7aa7ba4040438ead6708f45bc0332d5679a7ba4040e46e6b6608f45bc024c3e050aeba4040cc43a67c08f45bc024c3e050aeba4040cc43a67c08f45bc087f2aa73b1ba4040d2318c6008f45bc087f2aa73b1ba4040d2318c6008f45bc0fde88a08b5ba4040d7bd158909f45bc0fde88a08b5ba4040d7bd158909f45bc0b5ac5681b5ba404072ad516a0af45bc0b5ac5681b5ba404072ad516a0af45bc06224c511b5ba4040
  bbox:
  - -111.8132284
  - 33.4582223
  - -111.8130113
  - 33.4586641
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000906 — Lehi School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1913/1939 brick stucco classroom building approx 148x59ft after addition, flat roofs, curvilinear parapet/bell-tower over west entry, cast-stone cornice, pedimented flat porches N/S/W, large double-hung classroom windows. Photo 1 viewed.

## Match decision

Chosen GERS `213c0b12-1151-48ce-9921-8f69b2b61f36` v1, score 24.3, dist 15.7 m,
area 854.9 m², margin vs next listed candidate 15.9.
named Mesa Historical Museum footprint 855m2 dist15.7m, dimensions fit documented school; identity by name/size convergence, identity_held (score24.3).
Anchor = footprint ring vertex-mean (-111.81312971, 33.45847546), never the NRHP point
(-111.81337691699997, 33.45835770700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos, on modelled walls.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/vigas/dormers as documented; lettering not modelled.

5. Fix round (stage-5): bell tower raised/legible with bell arch + stepped curvilinear parapet crest; N/S porch slabs given corner posts; west window behind tower removed. Regression check vs stage-3: no evidenced feature deleted, no unevidenced complexity added; identity/footprint/GERS/anchor unchanged (any merged/assumptive/reassigned cap is unfixable in geometry).

Heights eave 5.0 m / total 7.2 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note). Wall [0.88, 0.83, 0.74, 1], roof [0.78, 0.74, 0.68, 1],
dark-glass accent [0.08, 0.11, 0.15, 1], texture stucco. Gaps/inference and identity flags are in
held_reason and the match decision above; unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient or the gap is flagged above.

## Judge reviews

# Judge - 01000906 Lehi School

Scores: 3.5/3.5/3/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: curvilinear parapet/bell-tower over west entry barely legible; N/S porch slabs float without posts
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent judge (did not sculpt); front and opposite-elevation renders of candidate.gltf compared with Section 7 text, NPS photos where digitized, and README palette/match. Renderer ignores wall texture, so materials scored from sculpt.py/README palette and texture field.

Long flat-roof classroom block, regular large double-hung rhythm, cast-stone cornice band, west entry projection with arch and pedimented flat porches are present. Defining curvilinear parapet/bell tower is reduced to a small parapet box. Palette from sculpt.py/README: pale brick-stucco, pale inset flat roof behind parapet, dark glass.

Regression/detail: flat roof pale inset correct, no roofless range, openings regular (bowtie render), bands trim not accent-black, west porch columns present but north/south slabs unsupported, no unevidenced chimney/dormer/signage. Footprint capped at 3: name/size convergence, score 24.3 at 15.7 m, identity_held.

## Re-judge (stage-5, separate re-judge)

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: bell tower still a small crest rather than the photo's prominent curvilinear parapet tower; assumptive identity caps footprint
footprintProblem: none

Category order: massing/roof, openings/bays, features, materials/color, footprint fit. Independent re-judge (separate from sculptor/judge/fixer); candidate (=stage-5, hash-verified) front+opposite renders vs Section 7/photos, README palette, stage-3 regression. Renderer ignores wall texture; palette/texture scored from sculpt.py/README.

Flat regular classroom windows, raised bell tower with bell arch and stepped curvilinear crest, and N/S porch corner posts fix the stage-3 floating slabs; west window behind tower removed. Tower remains underscaled vs Section 7/photo. Palette: pale brick-stucco, pale inset flat roof behind parapet, dark glass. Regression/detail: no roofless range, bands are trim not accent-black, no unevidenced chimney/dormer/signage; identity_held cap unchanged, mean below bar.
