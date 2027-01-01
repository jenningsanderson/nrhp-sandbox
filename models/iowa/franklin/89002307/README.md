---
nrhp_ref: '89002307'
name: "Reeve Electric Association Plant"
state: iowa
county: Franklin
city: SW of Hampton
address: "RR 1, SW of Hampton"
gers_id: f9b887db-e271-45dd-8f75-a502efeb5447
status: held
held_reason: "independent re-judge mean 3.40 below pass bar / footprint fit 3.5; largest: Three lightning-bolt medallions remain tiny/dark at the roofline vs the large circled bolts in the frieze in NPS photo 7 (south facade, looking north); four intake houses are louvered boxes vs solid sign panels in the photo; flat roof still shows diagonal two-tone shading."
footprint_problem: none
lon: -93.2329938875
lat: 42.687357175
eave_height_m: 9.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89002307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89002307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89002307
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 3.5}
  footprint_fit: 3.5
  footprint_problem: none
  held_reason: "independent re-judge mean 3.40 below pass bar / footprint fit 3.5; largest: Three lightning-bolt medallions remain tiny/dark at the roofline vs the large circled bolts in the frieze in NPS photo 7 (south facade, looking north); four intake houses are louvered boxes vs solid sign panels in the photo; flat roof still shows diagonal two-tone shading."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -93.2329938875
  lat: 42.687357175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000400576ebeb4e57c08a1d8d43fd574540cfed6f1aec4e57c0b49c3a45fd5745409348ec24ec4e57c07b4e7adff8574540b9612530e74e57c00adb4fc6f8574540ef01ba2fe74e57c087b47c13f95745400d350a49e64e57c09ef64a0ff95745401f5be03ce64e57c066b73b10fe57454081c6f1e8eb4e57c0bfe8972dfe574540400576ebeb4e57c08a1d8d43fd574540
  bbox: [-93.2331631, 42.6872795, -93.2328026, 42.6874444]
publishable: false
---

# 89002307 - Reeve Electric Association Plant

Bespoke sculpting script `sculpt.py` (clean, no arguments, writes
`candidate.gltf` beside itself; candidate = stage 5). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf`
(judge fix round; stage 4 was the judge gate, no geometry). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held — stage-5 fix done, awaiting independent re-judge**
(quality scores in front matter are the stage-3 judge's; not re-scored here).
NPS Text+Photos fetched cache-first into iowa-2026-12-31/nps-cache,
sequential paced, no 429; Section 7 read, photos viewed.

## Evidence

1936 REA power plant, grey concrete/reinforced steel, Art Moderne influence: horizontal bands of metal-frame windows, smooth walls, decorative stylized panels around roofline, flat asphalt+gravel roof, basement + large open engine room, windows east/south/west, small north rooms, two small doors + large work door. Photos: south facade five bays of tall grid windows two levels with three lightning-bolt medallions and four air-intake houses in front; east/west large grid windows; contributing foundations/tanks/structures around site not modelled except intake houses.

## Match decision / footprintProblem

Index GERS retained: named 'REA Power Plant Museum', 29.5x18.2 m footprint fits main plant; footprintProblem none. Anchor unverified.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.62,0.6,0.55,1], roof [0.3,0.3,0.3,1], accent [0.16,0.22,0.28,1], texture
   concrete. Eave 9.6 m, total 10.0 m.
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: flat roof rebuilt as a single roof plane with parapet rim only (covering trim slab that rendered as a two-tone split triangle removed), stylized roofline panels over south bays, wider five-bay two-level grid windows, enlarged lightning medallions with stepped bolt, louver slats on the four air-intake houses. Status stays held awaiting re-judge.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 fb56cf58); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.0
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.40
- verdict: HELD
- footprint_problem: none

Largest discrepancy: Three lightning-bolt medallions remain tiny/dark at the roofline vs the large circled bolts in the frieze in NPS photo 7 (south facade, looking north); four intake houses are louvered boxes vs solid sign panels in the photo; flat roof still shows diagonal two-tone shading.

Regression/detail pass: Single flat roof plane with parapet, five-bay two-level grid windows and roofline panels retained; regular grid openings, no bowtie/X beyond triangulation.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
