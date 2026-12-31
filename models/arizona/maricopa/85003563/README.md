---
nrhp_ref: '85003563'
name: Professional Building
state: arizona
county: maricopa
city: Phoenix
address: 137 N. Central
gers_id: 23980449-8142-474a-b724-ee93a41ea6df
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07346967
lat: 33.45010788
eave_height_m: 42.0
total_height_m: 45.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85003563.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85003563.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85003563
sculpt: sculpt.py
anchor:
  lon: -112.07346967
  lat: 33.45010788
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001d739eb1af045cc091de26929eb940401152b7b3af045cc006d50627a2b94040e126a3cab0045cc01e17d522a2b9404045a1c096b2045cc0cb187a1fa2b94040ccce47beb7045cc0e35a481ba2b94040a24f9abcb7045cc00e8a41bb9eb94040a27dace0b7045cc00e8a41bb9eb94040e33e28deb7045cc0ff4a9d3699b940403d1460b3b7045cc0ff4a9d3699b940401395b2b1b7045cc08a82cfc595b9404035b56cadaf045cc0193db7d095b940405f341aafaf045cc01717a29e99b940401d739eb1af045cc091de26929eb94040
  bbox:
  - -112.073723
  - 33.4498832
  - -112.0732225
  - 33.450261
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85003563 — Professional Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1930-31 Professional Building: 12-story steel frame, 140x150ft, cast concrete/marble/Indiana limestone, rose granite street level, Los Angeles Moderne, cast Phoenix birds, deco spandrels, stepped-back tower geometric parapets, steel casements, recessed deco entry, remodeled storefronts. Text+photo viewed.

## Match decision

Chosen GERS `23980449-8142-474a-b724-ee93a41ea6df` v2, score 90.0, dist 0.0 m,
area 1909.4 m², Overture height 22.749771118164062, name Hilton Garden Inn Phoenix Downtown.
point-in merged Hilton Garden Inn footprint 46x42m; stepped tower modelled within footprint, identity_held merged with adjacent Steinegger block. Anchor = footprint ring vertex-mean (-112.07346967, 33.45010788),
never the NRHP point [-112.07340587099998, 33.45011034700008].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 42.0 m / total 45.0 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.8, 0.74, 0.64, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE ashlar.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged footprint shrunk/flagged; setbacks step earlier in 3 tiers + crown (base no longer bulky 46x42m to 32m), deco spandrel strips/bands, abstract stepped Phoenix-bird panels at entry/parapet, recessed deco entry. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85003563 Professional Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged Hilton Garden Inn footprint and a bulky 46x42m base stepping back too late, versus the documented stepped-back 12-storey tower; cast Phoenix birds/deco spandrels absent
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Limestone-toned palette, regular steel casements, granite base, deco entry panel and geometric parapet steps present. Identity cap: merged footprint (adjacent Steinegger block).

Palette/wall baseColorFactor check: wall baseColorFactor ABSENT in
candidate.gltf — wall colour is carried only by the embedded wall texture
(mean colour approx. the README WALL palette); roof/trim/accent
baseColorFactors are present as raw palette values. Sculptor brief predated
the encoding mandate, so absence is noted here and reflected in the
materials score, not treated as a separate geometry failure.

Regression/detail check: stage-3 candidate compared with rounds/stage-1/2
concept (massing -> openings -> materials); no complexity-without-evidence
regression found — windows remain regular in rhythm (no irregular overlapping
openings), and silhouette details (parapets, cornices, towers/caps, dormers,
sign panels without invented lettering, no invented chimneys/statues) were
checked against nomination text/photos. Renderer painter-sort triangulation
not counted as geometry.

Ship everything with quality noted; below-bar: fix round should address the largest discrepancy, then independent re-judge.

## Re-judge (stage-5)

Independent re-judge (did not sculpt), 2026-12-31. Stage-5 `rounds/stage-5.gltf`
(= candidate.gltf, verified byte-identical) rendered from two azimuths and
compared with stage-3 render, nomination text/photos in `cache-az8-9/`, and
prior judge largest discrepancy. Category order: massing/roof, openings/bays,
features, materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3; identity caps from README held_reason retained where footprint
is partial/merged/assumptive/reassigned/complex.

Final scores: 3.5/3.5/3.5/4/2.5 = 3.40
Verdict: HELD
Largest discrepancy: merged Hilton Garden Inn footprint including adjacent block; placement unverified
footprintProblem: merged

Critique: Setbacks now step earlier in 3 tiers plus crown (bulky base removed), deco spandrel strips/bands, abstract stepped Phoenix-bird panels and recessed deco entry added; birds weakly legible at scale. Regression/detail: casement rhythm regular, bird panels abstract without lettering, tiering is documented silhouette.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.8, 0.74, 0.64, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
