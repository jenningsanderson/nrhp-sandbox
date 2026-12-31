---
nrhp_ref: '85002895'
name: Rehbein Grocery
state: arizona
county: maricopa
city: Phoenix
address: 1231 Grand Ave.
gers_id: d65bad11-6eb2-4877-ba24-0c0982f8cfa6
overture_version: 1
status: finished
held_reason: null
lon: -112.08929342
lat: 33.45665147
eave_height_m: 7.2
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002895.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002895.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002895
sculpt: sculpt.py
anchor:
  lon: -112.08929342
  lat: 33.45665147
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000efd23c36b8055cc061fa5e4370ba4040deaf027cb7055cc0b55a16026fba4040bc58bd68b4055cc018e0ccf973ba4040b5954d6fb5055cc0763ef2bd75ba404062c8a0c9b4055cc0edf88ac976ba4040baf3c473b6055cc0a4ca8ba779ba40406c50453bb8055cc0177838cb76ba4040cb6f873cb8055cc01eb7a9cb73ba4040de0b27c4b7055cc09c548f8f71ba404043024697b7055cc049fa0f4471ba4040efd23c36b8055cc061fa5e4370ba4040
  bbox:
  - -112.0893699
  - 33.4565127
  - -112.0891363
  - 33.4568376
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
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

# 85002895 — Rehbein Grocery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf`, `stage-7.gltf` (= candidate, round-3 fix).
Status held: stage-7 round-3 fix addressing re-judge's largest discrepancy; awaiting re-judge.

## Evidence

1924 Rehbein Grocery: brick/tan+beige brick, 60(w)x80ft documented (inventory form; earlier 60x50 reading corrected at stage-6 re-judge), flat built-up roof parapet with sign panel, chamfered corner entry, wood display storefront, late canopy wrapping the corner, large side-wall sign panel, 1/1 wood double-hung windows, brick/stucco addition east. Form+1983 photo viewed: 2-story corner block with 1-story wing on Grand Ave diagonal.

## Match decision

Chosen GERS `d65bad11-6eb2-4877-ba24-0c0982f8cfa6` v1, score 39.0, dist 1.0 m,
area 457.4 m², Overture height 7.2, name Cha Cha's Tea Lounge & Kava Bar.
score 39.8, 1.0m, diagonal L footprint modelled as corner block + wing ranges only. Anchor = footprint ring vertex-mean (-112.08929342, 33.45665147),
never the NRHP point [-112.08935677399995, 33.456600277000064].

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 44°),
   modelled bbox within footprint; merged/oversize blocks shrunk to documented
   dimensions as noted above.
2. Openings/features: dense regular dark-glass strip-panels (sub-panels ≤1.1 m,
   trim backing) on modelled wall planes of each range only, storefronts,
   entries, porches/porticos/arcades as documented; no invented
   chimneys/dormers/signage (blank pale sign panels where documented).
3. Refinement: parapets/cornices/bands/pilasters; flat roofs pale inset behind
   parapets; accent near-black is dark glass only.

Heights eave 7.2 m / total 7.9 m from nomination
stories/dimensions, photo proportion and Overture height where consistent.
Palette WALL [0.66, 0.48, 0.38, 1] ROOF [0.74, 0.7, 0.64, 1] TEXTURE brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos (or, where
not digitized, the inventory form inside the Photos PDF) were sufficient,
except Luhrs where NPS PDFs are placeholders and SAH/Wikipedia corroborated.

## Stage 5 fix round

5. Fix round (stage-5): complex diagonal L footprint flagged; massing shrunk toward documented 60x50ft (corner block + lower east addition + 1-storey wing), storefronts on street faces only, canopy/sign panel retained. Wall colour encoding: write_model(stage=5, texture_from_stage=5, wall_color_from_stage=5) so wall baseColorFactor is emitted. Regression check vs stage-3: no evidenced feature deleted without judge basis, no unevidenced complexity added; GERS/footprint/anchor unchanged (partial/merged/assumptive/reassigned caps are unfixable in geometry and remain flagged).

## Stage 6 fix round (round 2)

6. Fix round (stage-6): stage-5 regression repaired — masses rejoined into one connected documented L (corner block extended south to v=-2, wing extended east to u=6, volumetric overlap u4..6 x v-2..-1; east addition shares u=12 face), south window row confined to the wing south wall (was running past the wing into empty air), and sign panel/canopy/wing fascia embedded 0.15 m into their walls so no fragments float. Documented form retained: 2-storey corner block, lower east addition, 1-storey wing, corner entry, street-face storefronts, blank sign panel, late canopy. Wall colour encoding kept: write_model(stage=6, texture_from_stage=6, wall_color_from_stage=6). Regression check vs stage-3/stage-5: connected silhouette restored, no evidenced feature deleted, no unevidenced complexity added; GERS/footprint/anchor unchanged (complex-footprint cap remains flagged, unfixable in geometry).

## Stage 7 fix round (round 3)

7. Fix round (stage-7): chamfered corner entry built at the NE corner — east addition's square corner cut to a chamfer face (14.3,12.6)-(16.3,10.6) with custom walls/parapet/inset roof, entry door and a window over it on the chamfer (replacing the east-face door); late canopy now wraps north -> chamfer (diagonal slab) -> east, embedded/overlapping at the joints; large blank two-panel side-wall sign added on the east wall beside the chamfer (small blank sign below, documented north parapet sign panel retained, no invented lettering). Upper openings thinned to the photo: 2 tall 1/1 double-hung north (+1 over the chamfer entry), 3 west; invented regular rows on the unseen south wing wall and east upper wall removed, east ground windows thinned to 2 under the canopy, wing storefront made sparse. Documented dims corrected to 60(w)x80 ft. Wall colour encoding kept: write_model(stage=7, texture_from_stage=7, wall_color_from_stage=7). Regression check vs stage-6: connected L massing/heights unchanged, no evidenced feature deleted, no unevidenced complexity added; GERS/footprint/anchor unchanged (complex-footprint flag remains, unfixable in geometry).

## Judge reviews

# Judge — 85002895 Rehbein Grocery (Maricopa, tranche az8-9)

Independent judge (did not sculpt), 2026-12-31. Candidate `candidate.gltf`
rendered isometrically and compared with nomination text/photos in
`cache-az8-9/` (Section 7 / inventory form + photos as available; Luhrs NPS
PDFs are placeholders, secondary corroboration noted in README).
Pass bar: mean>=3.5, no category <3, footprint>=3. Identity caps from
README held_reason applied to footprint score where stated.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: diagonal L footprint (457m2) is larger/more complex than documented 60x50ft grocery, modelled as 2-storey corner block plus wing with storefronts on multiple faces
footprintProblem: complex

Category order: massing/roof, openings/bays, features, materials/color,
footprint fit.

Critique: Corner entry, display storefront, upper double-hung rhythm, sign panel and canopy fascia present, but addition/wing relationship and Grand Ave diagonal frontage are not clearly resolved.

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

Final scores: 2.5/3/3/4/2.5 = 3.00
Verdict: HELD
Largest discrepancy: diagonal L footprint larger/more complex than documented 60x50ft grocery; stage-5 masses disconnected with floating fragments
footprintProblem: complex

Critique: Massing shrunk toward documented size and storefronts confined to street faces, but render shows corner block/wing gap and floating canopy/sign fragments — a regression vs connected stage-3 L. Regression/detail: this disconnected complexity is without evidence and must be rejoined; window rhythm otherwise regular, blank sign panel retained.

Palette/wall encoding verified: wall material now carries baseColorFactor
[0.66, 0.48, 0.38, 1] in stage-5/candidate glTF (absent at stage-3), matching README WALL
palette, with wall texture retained; roof/trim/accent baseColorFactors also
present as raw palette values. Materials score reflects documented
wall/roof/trim colours and texture distinction.

## Re-judge (stage-6)

Independent re-judge (did not sculpt), 2026-12-31. Stage-6
`rounds/stage-6.gltf` verified byte-identical to `candidate.gltf`
(md5 e9830202a1cbe36c03b5cf48118d0472), rendered from two azimuths and
compared with stage-5/stage-3 renders, the inventory form and 1983 photo
in `cache-az8-9/` (Text PDF not digitized), and the prior largest
discrepancy. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3.

Final scores: 3.5/3/3.5/4/3 = 3.40
Verdict: HELD
Largest discrepancy: photo's chamfered corner entry with canopy wrapping the corner and large side-wall sign panel is modelled as an east-face door with north-only canopy/sign; wing is long and plan shrunk within the footprint
footprintProblem: complex

Critique: Stage-6 fix verified — corner block, east addition and wing now
form one connected L with volumetric overlap, the south window row is
confined to the wing wall (stage-5's three floating windows gone), and
sign panel/canopy/wing fascia are embedded with no floating fragments in
either azimuth. Documented form retained: 2-storey flat-roof parapet
corner block (7.2 m), lower east addition, 1-storey wing, street-face
storefronts, blank parapet sign panel, late canopy. Dimension correction:
the form reads 60 (w) x 80, not the README/prior-judge 60x50 ft, so the
457 m2 diagonal-L footprint area matches the documented building; model
ranges sit mostly inside it (slight wing NW-corner overshoot, south-east
footprint strip left empty, modelled plan ~319 m2), hence footprint 3
rather than the prior cap, still flagged complex. Openings remain denser
than the photo upstairs (4 north + 5 west vs 2-3 visible tall 1/1
double-hung) with regular invented rows on unseen south/east faces.

Palette/wall encoding verified: wall material carries baseColorFactor
[0.66, 0.48, 0.38, 1] with brick texture in stage-6/candidate glTF,
matching README WALL palette; roof [0.74, 0.7, 0.64, 1], trim and accent
baseColorFactors also present. Colour is darker/more saturated than the
documented tan and beige brick, reflected in materials not scoring higher.

Regression/detail check: vs stage-5, disconnection regression fully
repaired and no evidenced feature deleted; vs stage-3, connected
silhouette restored without the multi-face storefront spread. Window
rhythm regular, no overlapping openings; silhouette details checked —
parapets, blank sign panel without invented lettering, canopy/fascia, no
invented chimneys/dormers/statues. Renderer painter-sort triangulation
not counted as geometry. Below bar on mean only; ship with quality noted.

## Re-judge (stage-7)

Independent re-judge (did not sculpt), 2026-12-31. Stage-7
`rounds/stage-7.gltf` verified byte-identical to `candidate.gltf`
(md5 ec438c145d24a5c98aeb2a96998708c8), rendered from two azimuths and
compared with stage-6 render, the inventory form and 1983 photo in
`cache-az8-9/` (Text PDF not digitized), and the prior largest
discrepancy. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3,
footprint>=3.

Final scores: 3.5/3.5/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: chamfer sits on the lower east addition rather than the full-height main corner, and the long wing/modelled plan (~319 m2) still shrinks within the 457 m2 diagonal-L footprint
footprintProblem: complex

Critique: Stage-7 fix verified — the NE corner is now a true chamfer
face (14.3,12.6)-(16.3,10.6) carrying the corner entry door with a
window over it, the late canopy wraps north -> diagonal chamfer slab
-> east with embedded/overlapping joints and no floating fragments in
either azimuth, and the large blank two-panel side-wall sign (small
blank sign below, north parapet sign panel retained, no invented
lettering) is on the east wall beside the chamfer, as in the photo.
Openings thinned to the photo: 2 tall 1/1 double-hung north (+1 over
the chamfer entry), 3 west, 2 east ground windows under the canopy,
sparse wing storefront; the invented regular rows on the unseen south
wing wall (visible blank in the render, stage-6's six windows gone)
and east upper wall are removed. Documented form retained: 2-storey
flat-roof parapet corner block (7.2 m), lower east addition, 1-storey
wing, street-face wood display storefronts; documented dimensions
60(w)x80 ft match the footprint area, so footprint stays 3, still
flagged complex for the diagonal L / shrunk plan / slight wing
overshoot noted at stage-6.

Palette/wall encoding verified: wall material carries baseColorFactor
[0.66, 0.48, 0.38, 1] with brick texture in stage-7/candidate glTF,
matching README WALL palette; roof [0.74, 0.7, 0.64, 1], trim
[0.88, 0.83, 0.72, 1] and accent [0.1, 0.14, 0.18, 1]
baseColorFactors also present. Colour remains darker/more saturated
than the documented tan and beige brick, reflected in materials not
scoring higher.

Regression/detail check: vs stage-6, connected L massing/heights
unchanged, no evidenced feature deleted, and the only added
complexity (chamfer walls/parapet/inset roof, diagonal canopy slab,
side-wall sign) is directly evidenced by the photo/form (corner
entry, late canopy, sign panel at parapet); vs stage-3/stage-5 no
disconnection or multi-face storefront spread has returned. Window
rhythm regular, no overlapping openings; silhouette details checked —
parapets, blank sign panels without invented lettering, canopy/fascia,
no invented chimneys/dormers/statues. Renderer painter-sort
triangulation not counted as geometry. Passes the bar; ship with
quality noted.
