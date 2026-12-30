---
nrhp_ref: '84002489'
name: Methodist-Episcopal Church of Marysville
state: montana
county: Lewis and Clark
city: Marysville
address: 3rd St.
gers_id: 8c0bdb19-1569-4511-9ba3-05b0feeb8fd4
status: finished
publishable: true
held_reason: null
lon: -112.30002640000001
lat: 46.75030932
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002489
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.30002640000001
  lat: 46.75030932
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000005000000c235d2ad32135cc065cee9680b604740028fb97c35135cc084d3275e0a60474038a5171035135cc049658a3908604740f84b304132135cc02b604c4409604740c235d2ad32135cc065cee9680b604740
  bbox:
  - -112.3001396
  - 46.750251
  - -112.2999423
  - 46.7503482
  index_anchor_offset_m: 107.49
---

# 84002489 Methodist-Episcopal Church of Marysville — tranche E rebuild
Status: finished publishable-ASSUMPTIVE in index; candidate rebuilt, index/models-by-gers untouched. Footprint identity inferred — confirm before index promotion.
Evidence: old docstring + index (one-storey rectangular steep gable; square belfry over projecting west vestibule ~6ft; paired doors/transom; 2 windows flank entry; 3 6/6 windows each north/south; flared pyramidal belfry, ball-and-spire, louvered; clapboard covered corners; east board-and-batten 1958; sandstone foundation; chimney NW roof; weathered unpainted siding). Queue cabin c9da4429 rejected; rooted 8c0bdb19 13.5x7.5m Grand/3rd.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002489.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002489.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/84002489
Anchor: local (0,0)=footprint area centroid, GERS 8c0bdb19-1569-4511-9ba3-05b0feeb8fd4; approx -112.300091,46.750300 bbox centre. NRHP point -112.300411,46.751245 locator only (~105m).
Stages/improvements: 1 nave/vestibule/belfry massing in rotated footprint frame -> 2 doors, flank+side windows, louver panels -> 3 ball-spire finial, louver slats, east battens, chimney (corner boards omitted after render check: dangled off rotated footprint).
Gaps: footprint identity assumptive; heights photo-estimated; east gable window inferred; vestibule/belfry proud of footprint rectangle.


## Stage 6 fix round (2026-12-29) — identity confirmed, candidate for judge
Assumptive label superseded: historical marker at Grand & 3rd
(46.75035,-112.30020), marker postal address 287 Grand Street, Overture
287 Grand Street address point (-112.300079,46.750288) inside footprint
8c0bdb19-1569-4511-9ba3-05b0feeb8fd4 (latest Overture 2026-12-16.0,
unchanged, 102 m2, centroid -112.300041,46.750300 = sculpt origin), and
satellite imagery shows the E-W ridge church SE of Grand/3rd. Rebuilt
with total length = footprint long axis 13.5 m (nave 11.65 m + 1.85 m
vestibule, ~6 ft per text) so vestibule/belfry no longer stand proud of
the polygon; 3x 6/6 windows each side, flanking 4/4, louvered belfry,
flared pyramidal cap + ball/spire, east board-and-batten, NW chimney,
sandstone foundation. Nomination text + photos read/viewed. Held flag
retained pending independent judge; index/models-by-gers untouched.

## Judge reviews

# JUDGE 84002489 Methodist-Episcopal Church of Marysville — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 4, openingsBays 3.5, features 4, materials 3.5, footprintFit 2.5, mean 3.5
- Largest discrepancy: Church form/belfry strong, but footprint identity is assumptive reassignment ~105 m from NRHP point (queue cabin rejected, Grand/3rd candidate inferred); vestibule/belfry proud of rectangle. Side 6/6 rhythm weak in render.
- Judge fix: Stage 4: rotated-frame corner boards, side window head strips, side belfry louver slats. Rendered iteration 4 (judge).
- Final scores (stage 4 where applied): massingRoof 4, openingsBays 4, features 4, materials 3.5, footprintFit 2.5, mean 3.6
- Verdict: HELD
- Reason: Mean 3.6 but FootprintFit=2.5 <3, so fails pass rule. Judge set HELD=True in sculpt.py and regenerated candidate (held=true in extras) so it cannot be promoted by mistake. Held pending field/satellite confirmation of footprint identity; form itself publishable-quality.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.


## Round 6 independent re-judge (2026-12-29, stage 6 candidate)
Independent judge (not sculptor). Rubric Footprint/anchor, Massing/roof, Openings/facade, Detail/material, each /5. Pass bar: footprint >=3, no category <3, mean >=3.5. Rematch re-verified independently against latest Overture via STAC/range-read (release 2026-12-16.0, no Overpass); candidate.gltf + iteration 6 + sculpt.py stage 6 inspected. No sculpt/index/models-by-gers edits by judge.
Candidate sha256 95b948d0a13873de0d326d77695732ea5529d784cc19f8155aacf01669165b69.
Identity VERIFIED (no longer assumptive): 8c0bdb19-1569-4511-9ba3-05b0feeb8fd4 (OSM w1135225490, 102 m2, centroid -112.300041,46.750300) contains the 287 Grand Street address point; total model length = footprint long axis incl. 1.85 m vestibule, bounds excess only 0.2-0.4 m (roof/steps).
Scores F/M/O/D: 4.0 / 4.0 / 3.5 / 3.0 = 3.625
Pass reasoning: steep gable nave, projecting west vestibule with paired doors + flanking windows, 3 windows per side, louvered belfry with pyramidal cap + ball/spire, east board-and-batten and NW chimney all present in geometry and read in render; beige weathered-clapboard read is plausible for unpainted siding despite missing wall baseColorFactor. Residuals (not blocking): belfry cap is straight pyramidal, not flared; louver slats protrude as sticks; candidate extras still say held=true with stale generic inference text — coordinator must flip held and clean extras on promotion, judge made no index edit.
**PASS (candidate form/footprint; metadata cleanup required on promotion)**

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002489 — Methodist-Episcopal Church of Marysville, Marysville (3rd St)**

Verdict: publishable, ASSUMPTIVE footprint (flagged; confirm before index promotion)
Source: NPS nomination Text+Photos PDFs fetched cache-miss sequential 2026-12-28, Section 7 read, photos viewed (west, north, south&west, east, interior)
Evidence: 1-story rectangular wood-frame, steep gable, west projecting vestibule (~6 ft) with square belfry, flared pyramidal cap + ball/spire finial, paired doors + transom, 2 flanking 4/4, 3x 6/6 windows N and S, NW chimney, sandstone foundation, clapboard, east board-and-batten rebuilt 1958
Footprint identity: queue candidate c9da4429-ce98-4ccf-bc30-046e3856d753 (21.4 m, 7.6x4.3 m, 33 m2, west of Grand St, ~90 m north of 3rd St) REJECTED — too small for nave+vestibule in photos. Model rooted in 8c0bdb19-1569-4511-9ba3-05b0feeb8fd4 (13.5x7.5 m, 101 m2, long axis ~E-W) at SE corner Grand & 3rd where NRHP marker stands; 3rd St address fits, west entry faces Grand. NRHP point is ~105 m NE of this footprint centre.
Model: eave 3.9 m, ridge 7.2 m, belfry cap 9.45 m, finial 10.05 m (photo-estimated, no Overture height); weathered clapboard. Bespoke pipeline/manual/84002489.py, footprint-rooted, no generator, no photo textures.
Iterations: 2. Render1 (SW, cf south&west photo): belfry too squat, vestibule roof flare too wide. Render2: tower raised, cap/finial raised, vestibule overhang tightened. Judge: massing/roof pass, openings pass (3 side bays, flanking windows, paired door), belfry pass, materials pass (weathered gray-brown), footprint fit assumptive as above.
Gaps: footprint identity inferred from marker/address/size/orientation, not field/satellite confirmed; heights estimated; shuttered windows modelled glazed; interior not modelled.
Files: pipeline/manual/84002489.py; models/montana/lewis_and_clark/models-by-gers/8c0bdb19-1569-4511-9ba3-05b0feeb8fd4.gltf; render1; render2; this file. Index/manifest not edited.

### Judge (separate, 2026-12-28)
Scores 4/4/4/3/2.5 -> 4/4/4.5/3.5/2.5. Largest discrepancy is the assumptive reassignment itself; kept **publishable-assumptive** (not index-promotable without field/satellite confirmation) because queue candidate is impossible (33 m2) and chosen footprint converges on marker/address/size/orientation. Judge form fix: weathered colour lightened (was near-black), belfry louver slats, larger ball finial, east B&B battens. Render: render3.
