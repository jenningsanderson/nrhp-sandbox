---
nrhp_ref: '02000741'
name: Lincoln Hospital
state: arizona
county: pinal
city: Casa Grande
address: 112 N. Brown Ave.
gers_id: 974b35fb-e75c-48da-aef5-759624ce6f77
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.74462973
lat: 32.87418838
eave_height_m: 3.8
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000741.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000741.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000741
sculpt: sculpt.py
anchor:
  lon: -111.74462973
  lat: 32.87418838
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b0202812a7ef5bc03b7c88fce96f4040fd868906a9ef5bc065fb35fee96f404027063708a9ef5bc0087b6efce46f4040971aa19fa9ef5bc09d3a45fde46f4040627a0ca0a9ef5bc092da7a3ce36f40402df41ceca8ef5bc092da7a3ce36f4040f75388eca8ef5bc08cc11e6ee26f40407653ca6ba5ef5bc0ce829a6be26f40401734886aa5ef5bc0b448c961e66f404045e0fe12a7ef5bc0ddc77663e66f4040b0202812a7ef5bc03b7c88fce96f4040
  bbox:
  - -111.7447281
  - 32.8740973
  - -111.7444712
  - 32.8743284
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000741 — Lincoln Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: awaiting re-judge after stage-5 fix (judge scores/verdict in JUDGE.md).

## Evidence (Section 7 read; Photos PDF viewed)

Lincoln Hospital: cast-concrete (Fricke) bungalow-referencing facility, 3000-4000sqft, cross-gabled metal panel roof with jerkin-head gables, smaller projecting entry wing forming small gable to street, 1/3 steel awning windows. Photo: pale concrete walls, light metal cross-gable roof, projecting front gable wing with grouped windows. No chimney documented - none modelled.

## Match decision

Chosen GERS `974b35fb-e75c-48da-aef5-759624ce6f77` v1, score 22.8, dist 17.2 m,
area 429.4 m², sources OpenStreetMap, USGS Lidar.
score 22.8, dist 17.2m, area 429.4m2 (4618sqft, somewhat over stated range, likely additions); nearest by 14.1 margin. Complex polygon decomposed north block + south/east wing.
Next candidate: 4ed00c4f-1d4d-4a07-a171-9d53bb35f1a7 score 8.7 dist 31.3 m area 301.9 m².
Identity: identity_held: assumptive nearest <=25m, oversize flagged.
Anchor = footprint ring vertex-mean (-111.74462973, 32.87418838), never the NRHP point [-111.74487582199998, 32.87429769700003].

## Model / stages / palette / heights

1. Massing: footprint decomposed into its actual rectangles/polygon on footprint
   axes (u at -0.1°), roof form per nomination; cross-gables kept separate where documented.
2. Openings/features: bay rhythm, doors/windows only on modelled walls; porches
   attached to those walls; defining porch/arch/tower/parapet features modelled legibly.
3. Refinement: parapet/coping/bands, documented chimneys only (none invented),
   brackets/canales/railings as documented; lettering not modelled.

5. Fix round (stage-5, addressing JUDGE.md largest discrepancy): Shrunk modelled blocks inside oversize assumptive footprint to documented 3000-4000 sq ft (~315 m2): L of two linear wings + small projecting entry wing, south strip/east excess dropped, no roofless strip. Added documented corner entry porch (knee wall, two thin metal posts, shed roof), 1/3 awning windows with bottom-sash rail, grouped 6/6 entry-wing windows, north double door, jerkin-head hip roofs on all wings; removed undocumented eave brackets. Regression: regular openings, no invented chimney.

Palette WALL [0.78, 0.76, 0.7] texture ashlar, ROOF [0.62, 0.66, 0.64], ACCENT [0.14, 0.18, 0.2]
— chosen to read as the documented material, not generic tan.
Heights eave 3.8 m / total 6.2 m from nomination form and
photo proportion. Gaps/inference flagged in held_reason, evidence and match
decision; unseen elevations follow the documented rhythm. Mapillary not used —
NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 02000741 (Pinal, tranche az4-0)

Judge did not sculpt this model. Evidence: nomination Section 7 and Photos PDF from cache-az4-0, candidate.gltf rendered with pipeline/render_gltf_png.py, sculpt.py palette/features checked directly (renderer may view fronts from behind and shades walls tan; that was not scored as material).

Scores: 3/3/2.5/3.5/2.5 = 2.90
Verdict: HELD
Largest discrepancy: oversize assumptive footprint (429 m2 / 4618 sq ft vs 3000-4000 sq ft, 17.2 m away) decomposed with an extra south strip that has no roof, while the documented corner entry porch is absent
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Cast-concrete Fricke building: cross-gabled metal roof, jerkin-head gables, small projecting entry wing, corner porch on knee wall with thin metal posts, 1/3 steel awning windows and 6/6 steel windows at entry wing, double door north. Model shows cross-gable massing and a jerkin-clipped (hip) north roof and pale concrete/light metal palette, but other gables are plain, roofs overlap messily, entry is a generic centred door with two windows, and eave brackets are undocumented. Openings do not read as awning/6/6 steel units.

## Regression / detail check
Regression/detail: stage-3 brackets add complexity without evidence; windows regular but wrong type. Silhouette: jerkin heads only approximated on one roof, corner porch/knee wall missing, no chimney invented (correct).

## Re-judge — stage-5 fix (separate critical judge, not sculptor/fixer)

Evidence: nomination Section 7 / inventory form and Photos PDF from cache (cache-az4-0 for 02000xxx, cache-az4-2 for 8500xxxx), candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered with pipeline/render_gltf_png.py plus multi-angle check, compared with rounds/stage-3.gltf. Renderer is tan/texture-blind; materials scored from sculpt.py palette/README. Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: assumptive oversize footprint (429 m2, 17.2 m away, identity_held) with model shrunk inside it; jerkin heads still read as hips
footprintProblem: too-big

### Critique
L of two linear wings plus projecting entry wing now fits the documented 3000-4000 sq ft, roofless south strip is gone, corner entry porch with knee wall/thin posts/shed roof, 1/3 awning windows, grouped 6/6 entry windows and north double door are present. Cast-concrete/metal palette plausible; openings are sparse and several render as small bowtie shards, cross-gable valleys are crude.

### Regression / detail check
Regression vs stage-3: undocumented eave brackets removed, no evidenced feature deleted, no invented chimney; added porch/windows are documented. Detail check: jerkin-head silhouette only partly legible, no signage invented.
