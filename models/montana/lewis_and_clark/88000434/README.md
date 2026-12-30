---
nrhp_ref: '88000434'
name: Algeria Shrine Temple
state: montana
county: Lewis and Clark
city: Helena
address: Neill and Park Aves.
gers_id: 0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6
status: finished
publishable: true
held_reason: null
lon: -112.04047252068966
lat: 46.59483729310345
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000434.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000434.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000434
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.04047252068966
  lat: 46.59483729310345
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000001d000000cdd9f11593025cc035a1ffd42e4c4740509610629d025cc0d66ab4c12e4c4740fd97b55e9d025cc08b4fa6762b4c474074f9c55b9d025cc0b6acb13a284c4740e5b10bab9d025cc021edda39284c4740267387a89d025cc034ee72b6254c4740f18dd7729d025cc034ee72b6254c47407410cf6d9d025cc060c77f81204c47408031b66b9d025cc06ef13a2c1e4c4740565348e89d025cc0d931642b1e4c4740a335abe39d025cc09a829087194c47404126be7f98025cc0947da191194c47406bd619df97025cc0283d7892194c4740caf55be097025cc0f8fa5a971a4c4740303a6a9695025cc07578639c1a4c47404e98309a95025cc08b941c661e4c4740251c1fd294025cc0b513ca671e4c4740843b61d394025cc0f011d66b1f4c474097f1a5a693025cc0ae505a6e1f4c474092c7783991025cc02bce62731f4c47401b66683c91025cc042a89c40224c47402d2d7eae91025cc0ade8c53f224c4740210c97b091025cc0117aec1d244c47407480bb4791025cc0a639c31e244c474086bd9a4d91025cc04a9462ec294c47405c24480092025cc02015b5ea294c47407a820e0492025cc06687f8872d4c47406dbaaf1493025cc0a74874852d4c4740cdd9f11593025cc035a1ffd42e4c4740
  bbox:
  - -112.0408879
  - 46.5945291
  - -112.0401138
  - 46.5951792
  index_anchor_offset_m: 57.72
---

# 88000434 Algeria Shrine Temple — tranche E rebuild
Status: finished/publishable in index (assumptive match score 29); candidate rebuilt, index/models-by-gers untouched.
Evidence: index group/judge summary (Moorish Revival 1921; 35x50ft recessed Moorish arch; 5 arched double doors; west minaret 175ft/53.3m; east onion dome; red brick first floor, buff diamond brick above; barrel-vault auditorium 48ft; north 10 circular windows) and judge fix (light recess, dark tracery, distinct vault tone, stacked tower windows, diamond grid, balcony rail). Old script had no docstring.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000434.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000434.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/88000434
Anchor: local (0,0)=footprint area centroid, GERS 0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6 (named Helena Civic Center); approx -112.040501,46.594855 bbox centre. NRHP point -112.039998,46.595243 locator only.
Stages/improvements: 1 polygon walls+cap, barrel vault arc, flanking towers, minaret to 53.3m, east dome -> 2 light Moorish recess+dark blind arches, 5 doors, stacked tower windows, north 10 discs, side windows -> 3 stringcourse, diamond parapet band, coping, balcony rail, finial disc, vault lunette.
Gaps: diamond brick simplified to rotated blocks; vault extent/axis inferred inside merged footprint incl. 1938-39 east addition; unseen elevations sparse; colours from text (B&W photos); candidate geometry cached 2026-11-18 queue, not re-verified vs latest Overture.

## Judge reviews

# JUDGE 88000434 Algeria Shrine Temple — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 2.5, features 4, materials 3, footprintFit 3.5, mean 3.3
- Largest discrepancy: Buff diamond-brick upper storey was only a parapet band; side walls blank; barrel vault reads as dark slab over merged footprint incl. later addition; south Moorish front small in render view.
- Judge fix: Stage 4: buff upper-storey band on south front, three diamond rows, re-stated Moorish tracery, extra arched side windows W+E. Rendered iteration 4 (judge).
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3, features 4, materials 3.5, footprintFit 3.5, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.5 (named Civic Center footprint, assumptive match, merged addition labelled), no category <3, mean 3.5. Borderline pass.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000434 — Algeria Shrine Temple (Helena)**

Verdict: publishable (pending separate reviewer/judge)
Match: matched-assumptive, score 29.0, tier B, assumptive=True, GERS `0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6`, 10.5 m.

Source: NPS nomination Text + Photos PDFs, cache-first sequential (see groupA.json materials). Section 7/description read and photos viewed before sculpting.

Evidence: Moorish Revival 1921; 35x50 ft recessed Moorish arch, 5 arched double doors, west minaret 175 ft/53.3 m, east onion dome, red brick first floor, buff diamond brick above, barrel-vault auditorium 48 ft, north 10 circular windows.

Match evidence:
- Candidate named 'Helena Civic Center' = nomination common name for Algeria Shrine Temple
- Neill/Park corner; south front edge 25 m, building extends north widening east (auditorium/ballroom + 1938-39 east fire-station addition)
- Footprint area ~3590 m2, height 9.11 m consistent with ballroom/auditorium walls; minaret not in Overture height

Model: bespoke `pipeline/manual/88000434.py` (shared primitives `_lewis_clark_a_builder.py`, adapted from Oregon builder pattern; geometry decisions in the per-ref script; no generator, no Overpass).
File: `models/montana/lewis_and_clark/models-by-gers/0e68ba88-65ff-4ab0-a54a-5c3d34eb55f6.gltf` (255778 bytes, 1727 tris, sha256 256b8232cf2b…).

Iterations (2): render1 (az315): arch recess blank pale, doors hidden, towers merged into facade, east dome underscaled render2: dark patterned recess + blind arches, 5 arched doors proud, protruding flanking towers, larger east onion dome, diamond parapet band
Renders: render1, render2.

Gaps:
- Diamond/intersecting brick pattern simplified to bands/blocks
- Barrel vault low-contrast from SW render; crenellation lost 1935 not modelled
- Unseen elevations sparse/inferred; colours from text (photos B&W)
- Candidates are cached 2026-11-18 queue geometry; GERS identity/geometry NOT re-verified against latest Overture 2026-12-16.0 (STAC) in this run.

### Judge (separate, 2026-12-28)
Scores initial -> final (massing/roof, openings/bays, features, materials, footprint): 3/2.5/3/2.5/4 -> 3.5/3.5/4/3.5/4. Largest discrepancy: arch recess inverted vs photo (red flat/pale arches; photo light interior, dark tracery) and barrel vault invisible (same colour as flat roof). Judge fix in `pipeline/manual/88000434.py`: light recess, dark blind-arch outlines, distinct vault tone (re-toned after pale-dome read), stacked tower windows, diamond grid, balcony rail. Render: render3. Final: **publishable**.
