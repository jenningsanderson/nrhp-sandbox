---
nrhp_ref: '80001448'
name: "Spirit Lake Public Library"
state: iowa
county: Dickinson
city: Spirit Lake
address: "1801 Hill Ave., Spirit Lake"
gers_id: 9d732177-9d3b-4d43-9d47-28f3dcf33c98
status: held
held_reason: "independent re-judge mean 2.80 below pass bar / footprint fit 2.0; largest: Footprint polygon 30.9x24.6 m is far larger than the 55x40 ft historic library (merged later mass), so fit fails; dark hip roof still dominates vs the shallow roof behind stone parapet coping in the NPS north/west photo, and the tripartite west frontispiece/Tudor-arched entrance reads only at the rear of the render."
footprint_problem: too-big
lon: -95.10190588
lat: 43.422134500000006
eave_height_m: 6.2
total_height_m: 7.45
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001448
quality:
  verdict: HELD
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "independent re-judge mean 2.80 below pass bar / footprint fit 2.0; largest: Footprint polygon 30.9x24.6 m is far larger than the 55x40 ft historic library (merged later mass), so fit fails; dark hip roof still dominates vs the shallow roof behind stone parapet coping in the NPS north/west photo, and the tripartite west frontispiece/Tudor-arched entrance reads only at the rear of the render."
  review_status: "independent re-judge (did not sculpt/fix), Iowa W3-16 + keokuk pair, 2026-12-31 stage-5 (keokuk candidate stage-6, see below)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.10190588
  lat: 43.422134500000006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123.json (hidden_files/iowa-2026-12-31)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000600000034f3e49a82c657c0d6dfb7c60cb64540ba79f4d088c657c0b2930bdf0cb645407ed470db88c657c0bc6e5ba505b645408028983185c657c07aaddfa705b6454082ec50a882c657c0c878399105b6454034f3e49a82c657c0d6dfb7c60cb64540
  bbox: [-95.1021031, 43.4220449, -95.1017215, 43.4222678]
publishable: false
---

# 80001448 - Spirit Lake Public Library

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

1912 Carnegie library, approx 55x40 ft, main floor over raised basement, hard brick with stone trim, shallow hip roof (shingles over orig tile), tripartite west frontispiece slightly projecting with stone 'Carnegie library' panel, engaged stone pillars with ball finials, stone parapet coping, Tudor-arched transom over 6-panel door with sidelights in stone frame reached by brick steps, tall rectilinear windows with transom panels grouped in threes under drip moldings on all elevations, rear stack area slightly narrower, small basement windows. Photos: north+west, main (W), north+east elevations viewed.

## Match decision / footprintProblem

Index GERS kept, footprintProblem too-big: 30.9x24.6 m / 747.6 m2 polygon is far larger than the 16.8x12.2 m historic library (later addition/merged mass east+north); historic west block modelled at west edge of polygon, offset west of vertex-mean anchor. Anchor unverified.

## Stages

1. Massing: evidenced volumes/roof forms as in `sculpt.py` massing().
2. Openings/features: doors/windows/bays at nomination/photo counts, regular
   rectangles/arches/Gothic/discs, no irregular overlap.
3. Materials/refinement: bands/cornices/foundation/trim, palette wall
   [0.42,0.2,0.16,1], roof [0.3,0.28,0.26,1], accent [0.16,0.2,0.24,1], texture
   brick. Eave 6.2 m, total 7.45 m (stage-5; stage-3 total 7.6 m).
   Candidate was stage 3 at the judge gate.
4. Judge gate (JUDGE.md): HELD, scores in front matter.
5. Fix round: flattened hip roof (6.95 m) behind stone parapet coping, deeper west frontispiece with sidelights, wider steps/landing, ball finials (stacked cylinders, not cones), drip moldings over west tripartite windows, raised-basement band shrunk 1.35->0.85 m. Footprint too-big rematch remains coordinator's; status stays held.
   Candidate = stage 5 (`rounds/stage-5.gltf`), re-rendered (`render.png`),
   held awaiting independent re-judge.

## Gaps

Unseen elevations regularised from text/photo rhythm; exact bay counts,
heights (where nomination gives none) from photo proportion; footprint
problem above limits placement/fit until coordinator rematch/judge.

## Independent Re-Judge — stage 5

Independent judge (did not sculpt/fix these), 2026-12-31, Iowa W3-16 +
keokuk pair. Candidate verification: candidate.gltf == rounds/stage-5.gltf (md5 b39e803d); render.png post-dates candidate, fresh render checked. Evidence: README evidence
summary spot-checked against NPS nomination text/photos in cache
`iowa-2026-12-31/nps-cache` (cache-first, no fetch, never Overpass);
fresh render compared with nomination photos. Pass = mean >= 3.5, no
category < 3, footprint fit >= 3.

- massing/roof: 3.0
- openings/bays: 3.0
- features: 3.0
- materials/color: 3.0
- footprint fit: 2.0
- mean: 2.80
- verdict: HELD
- footprint_problem: too-big

Largest discrepancy: Footprint polygon 30.9x24.6 m is far larger than the 55x40 ft historic library (merged later mass), so fit fails; dark hip roof still dominates vs the shallow roof behind stone parapet coping in the NPS north/west photo, and the tripartite west frontispiece/Tudor-arched entrance reads only at the rear of the render.

Regression/detail pass: Ball-finial pillars, parapet coping, grouped tall windows and shrunk raised-basement band retained; no bowtie/X openings beyond renderer triangulation, bay rhythm regular.

Fix next round: address largest discrepancy above (footprint
rematch/re-anchor is coordinator's where flagged), then independent
re-judge; ship everything with quality noted, iterate up to 10 rounds
while improving.
