---
nrhp_ref: 03000939
name: Jackson Hole American Legion Post No. 43
state: wyoming
county: Teton
city: Jackson
address: 182 N. Cache
gers_id: aa21f173-df9b-4227-adce-a7152265c6a7
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: Named candidate aa21f173-df9b-4227-adce-a7152265c6a7 v2 'American
  Legion Hall Post 43' (OSM+ML, 3.6 m from NRHP point, name-sim 0.69, score 53.6,
  317.0 m2, height 4.10 m); cross outline 22.2x20.7 m vs documented 18.3x20.1 m —
  porches/addition inflate the outline, hence too-big; cross form itself tracks the
  plan.
lon: -110.7620182
lat: 43.4816265
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000939
sculpt: sculpt.py
anchor:
  lon: -110.7620182
  lat: 43.4816265
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000001500000053acbfcac6b05bc02e701ef3a6bd4540beece8c9c6b05bc0edfc91d8a4bd4540dc7b5d2bc6b05bc082bc68d9a4bd4540121cf22ac6b05bc0e79b7e9aa4bd45404e092d90c5b05bc07c5b559ba4bd4540b949568fc5b05bc0a66a717ca3bd45405a89d40fc5b05bc03b2a487da3bd45405a89d40fc5b05bc0e26eb5f3a2bd4540de87cd11c3b05bc00cee62f5a2bd45407347a412c3b05bc03b9ad99da4bd45405bf1683ec2b05bc0cf59b09ea4bd4540ba10ab3fc2b05bc0b6813b50a7bd45405573147bc3b05bc08d028e4ea7bd4540e932eb7bc3b05bc003a3810ea9bd4540e3f9b1eec4b05bc0d923d40ca9bd4540189a46eec4b05bc068ca4e3fa8bd4540716ce289c5b05bc0d40a783ea8bd4540a70c7789c5b05bc06383e04ca7bd4540d6766e35c6b05bc0cec3094ca7bd45400c170335c6b05bc0c22ff5f3a6bd454053acbfcac6b05bc02e701ef3a6bd4540
  bbox:
  - -110.7621333
  - 43.4815354
  - -110.7618557
  - 43.4817217
publishable: false
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000939 - Jackson Hole American Legion Post No. 43

Bespoke sculpting script `sculpt.py` (no arguments; writes `candidate.gltf`, copied byte-identical to `rounds/stage-5.gltf`; stages 1-3 preserved in `rounds/`). Rendered with `pipeline/manual/render_fit.py` and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/JUDGE are the coordinator's; not touched by the stage-5 fixer. Status: **pending-rejudge** (stage-3 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos cache-first 2026-12-31 (200, paced); Section 7 read, photos viewed (SE corner Cache/Gill, south side, Legion sign). 1929 Charles Fox single-storey dark-brown log hall with basement, cross plan, metal-roofed gables on each wing, ~66ft east x 60ft north; west elevation three entrances each with own gable/porch on vertical log posts with log rails, central wing projecting west; 6/6 double-hung windows in pairs/triples as Section 7 enumerates, quarter-round chinking, saddle-notched corners, dark wood-shingle gables, concrete foundation rising east with basement casements and shed-canopy basement entrance, c.1954 SE bathroom addition in log siding with boxed corners.

## Match decision / footprintProblem

Named candidate aa21f173-df9b-4227-adce-a7152265c6a7 v2 'American Legion Hall Post 43' (OSM+ML, 3.6 m from NRHP point, name-sim 0.69, score 53.6, 317.0 m2, height 4.10 m); cross outline 22.2x20.7 m vs documented 18.3x20.1 m — porches/addition inflate the outline, hence too-big; cross form itself tracks the plan.

footprint_problem: `too-big` (single value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: N-S + E-W cross bars, intersecting metal gables, lower SE addition, concrete foundation. 2 Openings/features: three west entrances with gabled log-post porches, Section 7 window pairs/triples on all elevations, NE basement canopy on posts. 3 Materials: log courses/chinking bands, basement casements, Legion sign board (lettering abstracted). Render SW/west front viewed: dark cross-plan log hall, pale metal gables, porches and sign read against photos.

## Palette / heights

Dark-brown stained logs (clapboard texture carries colour), pale metal roof, dark windows/sign. Eave 3.2 m, ridge 5.7 m estimated from photos/ML height 4.10 m.

## Gaps / unmodelled complex members

Single-building listing. Trees, post-and-rail fence, sign lettering abstracted/unmodelled.

## Stage 5 fix (pending re-judge)

Stage-3 independent judge: mean 2.4, HELD (massing 2.5, openings 2.0, features 2.0, materials 3.0, footprint 2.5). Stage 5 rebuilds at documented ~18.3x20.1 m inside the too-big 22.2x20.7 m outline with distinct darker weathered-metal wing gables, ridge caps and eave shadow (ridge lowered to 5.4 m); restores the symmetrical three-porch west front (gabled porches on stout log posts, decks, log rails, doors flanked by 6/6 windows) and fixes the stage-3 triple-window bug so the central projection has three real windows per side, with paired/triple rhythm on other elevations; sign is smaller with lettering abstracted as pale dash rows; SE addition has log-siding bands, boxed corners and east/south windows; east concrete basement face, casements and shed-canopy basement entrance on three log posts are shown in `render-east.png` (main `render.png` is west/south-west). `candidate.gltf` == `rounds/stage-5.gltf`. FOOTPRINTS/anchor unchanged; JUDGE.md and county index untouched by the fixer.

## Judge reviews

# 03000939 — Jackson Hole American Legion Post No. 43 — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` against them. footprintProblem: `too-big`.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`088950f39731256c9b4a78e20c0928aaf42dd2445fcbcbf6d250bd2739b718e5`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 2.0 |
| Features | 2.0 |
| Materials / color | 3.0 |
| Footprint fit | 2.5 |
| **Mean** | **2.40** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Roof slab swallows the cross plan (largest).** Documented: single-storey
   dark log hall, ~66×60 ft, metal-roofed gables on each wing, low cabin
   scale. Render roof is a huge pale-grey intersecting slab with a muddled
   valley; wings read elongated (too-big 22.2×20.7 m outline vs documented
   18.3×20.1 m). Rebuild at documented dimensions with distinct wing gables,
   darker/weathered metal, and visible eaves/valleys.
2. **West front identity is missing.** Three entrances, each with own
   gable/porch on vertical log posts with log rails, central wing projecting
   west, each door flanked by 6/6 double-hung windows, triples on the central
   projection's north/south sides. Render shows at most two small porches,
   thin posts, no rails, and sparse single windows. Restore the symmetrical
   three-porch composition and paired/triple window rhythm on all elevations
   per Section 7.
3. **Sign and addition distract.** The blank black sign board is oversize and
   lettering-free where photos show the legible "Jackson Hole American
   Legion Post No. 43" sign; the SE c.1954 addition reads as a plain box.
   Shrink/letter or drop the sign; give the addition log siding, boxed
   corners, and its east/south windows.
4. **Foundation/basement barely present:** concrete foundation rising east,
   basement casements, and shed-canopy basement entrance on three log posts
   need an east render and visible modelling. Keep dark-brown log walls with
   chinking bands — directionally right, currently too uniform.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt/fix). Read `SKILL.md`, README,
prior JUDGE, nomination text/photos in Wyoming NPS cache, and
`render.png`/`render-east.png`. footprintProblem: `too-big`.
Verified `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 `5a9c07c6f6595a04c3d14b16d2d21adee018d92aa76c64c3b353a60b68c93e53`, both).

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **2.90** |

**Verdict: HELD — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 6+).**

Documented ~18.3×20.1 m rebuild inside the too-big outline and paired/triple
window rhythm help, and east basement/casements now show. Largest remaining:
(1) roof still dominates as a broad grey intersecting slab with muddled
valleys over low cabin-scale walls; (2) only two of three west gabled porches
are legible in the render, posts/rails thin; (3) sign's pale dash rows read
as a dotted flag-like board, not lettering; (4) east shed-canopy basement
entrance shows a detached T-post with near-invisible canopy, SE addition
still plain. Fix roof pitch/eave/valley legibility and porch/sign/canopy
detail next; keep dark log walls and documented size.
