---
nrhp_ref: '85002076'
name: Title and Trust Building
state: arizona
county: maricopa
city: Phoenix
address: 112 N. 1st Ave.
gers_id: cd7f4d09-3085-4a98-ba3c-a1a10edd3c44
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07557452
lat: 33.44960316
eave_height_m: 42.5
total_height_m: 45.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002076
sculpt: sculpt.py
anchor:
  lon: -112.07557452
  lat: 33.44960316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000f74086e9d6045cc03ea6fff686b940404d542580d1045cc079628cfe86b9404041333e82d1045cc0b95917128bb94040955faba9d1045cc0249a40118bb94040893ec4abd1045cc0ec46c4398fb940409b4d918dd1045cc081069b3a8fb94040c4cc3e8fd1045cc07f3caa5093b940403f1efaeed6045cc044801d4993b94040800aecd6d7045cc0afc0464893b94040b5aa80d6d7045cc0b583b64192b94040b67f0aecd6045cc0df02644392b940408c005dead6045cc04c7d0f4d8fb94040bb253960d7045cc0b7bd384c8fb940402766625fd7045cc0bdf671d98db94040aa5e23eed6045cc0bdf671d98db94040159f4cedd6045cc0dccd9daa8cb9404080df75ecd6045cc0125d610b8bb9404080df75ecd6045cc0d7169e978ab940409278793ad7045cc04257c7968ab94040e5147882d8045cc018d819958ab940405055a181d8045cc0e382d83e89b940404fc532a2d9045cc0ba032b3d89b940408565c7a1d9045cc06d3e09c787b94040ba055ca1d9045cc0eba7a4f386b94040f74086e9d6045cc03ea6fff686b94040
  bbox:
  - -112.0757833
  - 33.4494309
  - -112.0752869
  - 33.4498082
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

# 85002076 — Title and Trust Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting re-judge.

## Evidence

1930 Moderne 11-story+basement office, 140x100ft, brick and terra cotta with tufa trim, bricks lightening upward, geometric parapet, chevrons, 9th-floor band, steel casements with lower awnings, central entry. Photo of base viewed.

## Match decision

Chosen GERS `cd7f4d09-3085-4a98-ba3c-a1a10edd3c44` v1, score 90.0, dist 0.0 m,
area 1449.3 m², Overture height 45.6, name Orpheum Lofts.
point-in merged Orpheum Lofts footprint (46x42m); shrunk to eastern tower block 30x42m within footprint, identity_held merged. Anchor = footprint ring vertex-mean (-112.07557452, 33.44960316),
never the NRHP point [-112.07533562699996, 33.44955247300004].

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

Heights eave 42.5 m / total 45.6 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.62, 0.45, 0.36, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): merged footprint shrunk/offset flagged; invented stepped crown removed for geometric stepped parapet/merlons, chevron panels, tufa trim bands, pale upper spandrels for brick lightening upward, undocumented sign panel removed. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Judge reviews

# Judge — 85002076 Title and Trust Building (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3.5/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged Orpheum Lofts footprint with an invented large stepped crown block instead of the documented geometric parapet
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: 11-storey tower, regular steel-casement rhythm, 9th-floor band and central entry read, but chevrons, tufa trim, brick lightening upward and Moderne parapet geometry are absent; blank sign panel over entry is not documented lettering. Identity cap: merged footprint.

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
Largest discrepancy: merged Orpheum Lofts footprint; tower plan/placement within merged footprint unverified
footprintProblem: merged

Critique: Invented stepped crown removed; geometric stepped parapet/merlons, tufa bands, pale upper spandrels and chevron panels added (chevrons weakly legible at render scale), undocumented sign panel removed. Regression/detail: regular casement rhythm retained, no invented lettering/statue/spire; parapet merlons are evidenced Moderne geometry, not added complexity.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.62, 0.45, 0.36, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.
