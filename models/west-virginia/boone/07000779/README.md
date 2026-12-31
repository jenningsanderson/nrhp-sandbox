---
nrhp_ref: 07000779
name: Madison National Bank
state: west-virginia
county: boone
city: Madison
address: 375 Main St.
gers_id: 59de5a41-9462-41d4-82ae-f261f84e90d9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.82239986666666
lat: 38.0641589
eave_height_m: 11.0
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000779.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000779.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000779
anchor:
  lon: -81.82239986666666
  lat: 38.0641589
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ac55bb26a47454c0dca62ecf39084340941051f1a47454c00d1d9661370843402a21b30ea27454c00f0f61fc340843409b38b9dfa17454c0bbc84e893508434084132c69a07454c009241752340843409c86a8c29f7454c038fe9f1e36084340ac55bb26a47454c0dca62ecf39084340
  bbox:
  - -81.8225673
  - 38.0640967
  - -81.822251
  - 38.0642642
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000779 — Madison National Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` … `stage-5.gltf` (stage-4 = judged HELD candidate, stage-5 = candidate, pending re-judge).
Render in `render.png`.

## Evidence

1918 Beaux Arts Madison National Bank: three-story rectangular brick building, symmetrical limestone facade facing east on Main St, flat roof and parapet, dominated by a three-story multi-light arched window flanked by Corinthian pilasters, central double door with escutcheon/frieze/dentils, large dentiled cornice with 'Madison National Bank' frieze (lettering not modelled), alley side elevation asymmetrical with six 12-foot arched metal casements. Photos PDF is a not-digitized placeholder; form from Section 7 text only.

## Match decision

Top candidate score 43.3, Overture name exactly 'Madison National Bank', 223 m2, dist 21.7 m (NRHP point offset SW); 2nd is Boone-Madison Public Library 26.3 (the bank's later use, adjacent). Identity verified by exact name + east-facing narrow facade plan 26.6x9.2 m. Address renumbered: nomination 157 Main St vs record 375 Main St - flagged, not a different building.
Anchor = footprint ring vertex-mean (-81.82239986666666, 38.0641589),
never the NRHP point [-81.82265275899994, 38.06401345000006]. Footprint 223.1 m2,
dist 21.7 m, score 43.3, sources ['OpenStreetMap'],
name 'Madison National Bank'. Second candidate: 06c71178 score 26.3 area 217.6 name 'Boone-Madison Public Library'.
Confidence: medium-high (text only, photos placeholder). Footprint problem: none.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick body, limestone facade), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 11.0 m, total 12.2 m. Eave 11.0 m / total 12.2 m (parapet/cornice) from three stories with 12-foot side arches in Section 7; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Fix round WV3a (stage-5, pending re-judge)

Applied JUDGE.md fix instructions (evidence re-checked in cache-wv3). Orientation flipped per judge: limestone facade slab, three-story multi-light arch (now subdivided), central door, pilasters with capitals, escutcheon, dentiled cornice, name-frieze band (lettering excepted) and floral panels/discs moved to the east/SE (u-) Main St end; six 12-foot arched casements moved to the south (v+) alley elevation; long sides now brick-coloured/brick texture with stone sills, limestone only on facade. North/rear fenestration labelled INFERRED (text-only; Photos PDF not digitized). Standard isometric render regenerated. Stage-5 = candidate.gltf (hash-verified); render.png regenerated. Verdict remains HELD pending independent re-judge; no self-judging.

## Judge reviews

# JUDGE — 07000779 Madison National Bank

Independent judge (did not sculpt). Evidence: nomination Text Section 7 in cache-wv3 (1918 Beaux Arts, three-story rectangular brick building, symmetrical limestone facade facing east on Main St with river/railway at the west rear, flat roof/parapet, three-story multi-light arched window flanked by Corinthian pilasters, central double door with escutcheon/frieze/dentils, large dentiled cornice with name frieze and floral panels, asymmetrical alley side with six 12-foot arched metal casements, pedestrian alley along the south side); Photos PDF not digitized (placeholder), so text-only; render.png (rear/north side) and sculpt.py inspected (geometry not edited).

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Three-storey flat-roof parapet block of the right proportions; the limestone facade slab is placed on the NW (u+) end, opposite the documented east Main St front. |
| Openings/bays | 2.5 | Giant arched window, central door and six 12-foot arched casements are modelled but on the wrong elevations: arch/door on the NW rear end instead of the east/SE front, alley arches on the NE side instead of the south alley side; north/rear rhythms are invented and the multi-light arch has no subdivision. |
| Features | 3.0 | Pilasters, escutcheon block, story bands, dentil brackets and cornice band present as plain blocks; Corinthian capitals, acanthus/cross ornament, floral panels and name frieze (lettering excepted) absent. |
| Materials/color | 3.0 | Ashlar limestone tone correct for the facade, but the whole brick body is the same ashlar tan, losing the documented limestone-facade-over-brick contrast. |
| Footprint fit | 3.0 | Exact-name footprint, 223 m2, model extents trace the 26.6x9.2 m plan; orientation of facade and alley elevations against that footprint is flipped end-for-end/side-for-side. |

Final scores: 3.5/2.5/3.0/3.0/3.0 = 3.00
Verdict: HELD
Largest discrepancy: The limestone arched facade faces the NW rear end of the footprint instead of east to Main Street, and the six alley arches are on the opposite side from the documented south pedestrian alley.

Specific fix instructions:
- Move the limestone facade slab, three-story arch, door, pilasters, escutcheon and dentiled cornice to the east/SE (u-) end; move the six 12-foot arched casements to the south (v+) alley elevation.
- Make the long brick sides brick-coloured with stone sills, keeping limestone only on the facade; subdivide the great arch into multi-light glazing and add pilaster capitals/floral end panels.
- Label north/rear fenestration as inferred (text-only, photos not digitized) and re-render from the Main St facade.
- Regression/detail pass: side bay rhythm regular; silhouette flat parapet correct, no spire/statue-type error. No prior judged round.

footprintProblem: facade/alley orientation flipped against the footprint (arch facade on NW rear end, alley arches on NE side)

## Re-judge — stage 5 (independent, did not sculpt/fix)

Evidence re-read: JUDGE.md, README stage-5 fix, cache-wv3 nomination Section 7 (Photos not digitized, text-only), sculpt.py and render.png (candidate.gltf = rounds/stage-5.gltf, hash-verified). Bar: mean>=3.5, none<3, footprint>=3. Massing/roof 3.5 (three-storey flat-roof/parapet rectangular block, limestone facade now on east/SE u- Main St end; documented roof skylights absent and dark roof slab heavy); Openings/bays 3.5 (subdivided three-storey arch, central double door and six 12-foot arched casements now on the south v+ alley side; north/rear and upper alley fenestration inferred, arch glazing coarse in render); Features 3.0 (pilasters with capitals, escutcheon, acanthus/cross bands, dentil brackets, name-frieze band and floral panels/discs present as token blocks, Corinthian/floral carving not readable, lettering excepted); Materials/color 3.5 (limestone facade over brick long sides with stone sills now distinct); Footprint fit 3.5 (223 m2 exact-name plan traced, facade/alley orientation flip fixed). Regression: alley arch rhythm regular, flat-parapet silhouette correct, no spire/statue error.

Final scores: 3.5/3.5/3.0/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: Beaux Arts ornament (Corinthian capitals, acanthus/cross rows, floral panels) remains token blocks and the documented roof skylights are absent, though facade/alley orientation, arch subdivision and limestone-over-brick contrast are fixed.
footprintProblem: none
