---
nrhp_ref: 02000048
name: Montana State Arsenal, Armory and Drill Hall
state: montana
county: Lewis and Clark
city: Helena
address: 1100 North Main
gers_id: 16e71681-e607-4dd2-8514-3d012f5ef647
status: finished
publishable: true
held_reason: null
lon: -112.03226378
lat: 46.5985502
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000048.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000048.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000048
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03226378
  lat: 46.5985502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000014000000ce86a17a10025cc09ef7b5e4a74c47404742b68718025cc01355aea6a14c4740dd9497a116025cc0bc630c079d4c4740d602d60517025cc03f8adfb99c4c4740b35da10f16025cc08d7516629a4c47406d86657d14025cc0d4d9249a9b4c47407f564f9c12025cc036221807974c474080e6bd7b11025cc071f211e7974c4740ebcac23211025cc0304b3b35974c474027b8fd9710025cc0e80e07ae974c47406f22444310025cc0e2f5aadf964c47405ed72fd80d025cc070067fbf984c4740d00e13680b025cc0e6d484a39a4c4740f4e4f5bb0b025cc0c26e33709b4c47409b406c440b025cc04b8050cd9b4c4740b3b04c640b025cc0b6d4e6a49c4c47403090b1240a025cc038995d9c9d4c4740f365587b0e025cc09e53da2ca84c47403f598c1510025cc045b2eceea64c4740ce86a17a10025cc09ef7b5e4a74c4740
  bbox:
  - -112.0327472
  - 46.5983543
  - -112.0318691
  - 46.5988823
  index_anchor_offset_m: 55.85
---

# 02000048 Montana State Arsenal, Armory and Drill Hall — tranche E rebuild
Status: finished/publishable in index (assumptive, score 25.3); candidate rebuilt, index/models-by-gers untouched.
Evidence: index group/judge (Art Moderne 1940-42, 7-bay, flat roof/parapet, raised arched drill-hall roof, white + blue/black/gray bands, 4 pilasters beyond roofline, 3 double doors, bay window counts front 3/1/2 east 8/9 west 5/5 north 6/6; judge: signage band lettering not fabricated + flagpole, entry-bay panels removed, 3 east flank bays). Old script no docstring.
Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000048.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000048.pdf ; https://npgallery.nps.gov/AssetDetail/NRIS/02000048
Anchor: local (0,0)=footprint area centroid, GERS 16e71681-e607-4dd2-8514-3d012f5ef647; approx -112.032314,46.598619 bbox centre. NRHP point -112.032952,46.598382 locator only.
Stages/improvements: 1 rotated polygon walls, flat cap, arched drill-hall vault -> 2 3 double doors, front/east/west/north windows, 4 roofline pilasters -> 3 colour bands, signage band, steps, flagpole+plain flag slab.
Gaps: footprint front stepped/asymmetric vs symmetric 7-bay facade, entry west-of-centre in plan; glazing simplified; signage band only; rear third level/slope simplified; vault extent inferred; cached 2026-11-18 geometry not re-verified vs latest Overture.

## Judge reviews

# JUDGE 02000048 Montana State Arsenal, Armory and Drill Hall — tranche E

- Sculptor agent: d951a393-7010-418c-8c96-32486f61a191
- Judge agent (independent, blind to sculptor scores — none in README): 471d3b63-148c-4112-b51c-210edbf53ac8
- Independence: judge != sculptor. Scored from iteration-3 render, sculpt.py geometry/materials, README evidence/gaps, and index match/held evidence. Note: pipeline/render_gltf_png.py ignores wall baseColorTexture, so walls render tan; materials scored from WALL/TEXTURE in sculpt.py, not render tan.
- Pass rule: footprintFit>=3, no category<3, mean>=3.5. Else held.
- Initial scores (stage 3): massingRoof 3.5, openingsBays 3, features 3.5, materials 3.5, footprintFit 3, mean 3.3
- Largest discrepancy: 7-bay Art Moderne front and east flank rhythm unreadable in iteration-3 (one door, fragmentary bands); stepped/asymmetric footprint front vs symmetric facade; vault extent inferred.
- Judge fix: Stage 4: front bay-division pilaster strips, extra east-flank window bays (within documented counts), east blue/parapet bands continued. Rendered iteration-4-judge.png.
- Final scores (stage 4 where applied): massingRoof 3.5, openingsBays 3.5, features 4, materials 3.5, footprintFit 3, mean 3.5
- Verdict: PASS
- Reason: FootprintFit=3.0 (assumptive match, front asymmetry labelled), no category <3, mean 3.5. Borderline pass.
- Promotion: candidate.gltf only; index.yaml and models-by-gers/ untouched by judge. Coordinator promotes only PASS candidates.
