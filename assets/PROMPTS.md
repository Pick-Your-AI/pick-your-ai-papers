# Image generation record

## icon.png

Generated with Codex image generation (codex-cli 0.164.0) from the skill's option A prompt (`content icon prompt`) plus flat-surface rules; normalized with `content icon normalize --ground transparent`. Codex session `01a18b80-b331-71a0-897a-2026b76be3ce`, attempt 1, sha256 `522a1e70e9df7b3fde1d190b00adfd95b931cfcfba600991a43439166accc6d1`. Only public facts and the Pick Your AI palette were sent.

```text
NEON NIGHT REPO ICON · Pick-Your-AI/pick-your-ai-papers

Create one square 1024 × 1024 px image of a single repository glyph.
Use a simple geometric silhouette with a luminous outline and one accent spark.
Keep the background empty and the glyph inside the central 688 × 688 px square.
Size class SQUARE: a squarish glyph about 600 to 660 px on each side.

GLYPH: linked research papers. Two overlapping page outlines with a small three-node tree of hollow circles joined by lines in front of them.
SPARK PLACEMENT: the top node of the tree
PALETTE: outline #0F766E, glow #14B8A6; one spark in #B45309.
The spark is the only filled shape and the only element in #B45309; keep the
glyph outline in #0F766E so the spark remains distinct at small sizes.

No text, letters, numbers, words, logos, brand marks, human figures or third-party IP.

Produce four candidates. Use the tool's default seed.
The lock pass renders assets/icon.png as a flat glyph in the family's light-surface
inks, without a tile or glow. Do not render the repository name in the image.

SURFACE RULES (strict): the background is ONE flat solid #F0FDFA, perfectly uniform edge to edge: no vignette, texture, gradient, shadow, glow or noise. Draw the glyph with flat, uniform-width strokes in #0F766E only, no fills except exactly one small filled spark in #B45309. Use no other colours. One single glyph, centred, nothing near the edges. No text, letters, numbers, logos or marks.
```

## Deterministic showcase surfaces (`docs/images/banner.png`, `docs/images/card.svg`, `assets/social-preview.png`)

- Date (UTC): 2026-12-18
- Tool: `github-showcase-skill` `showcase.py 1.0.0` (`ct-std-v1`) using the single-amber Pick Your AI brand configuration (`config_sha256: 300b5450ece5975a6c6b35a7550fd3e8921fad5cd5d31a727fdd69af2f4db4e1`) and `assets/icon.png` above.
- `docs/images/card.svg` now uses the brand kit's teal 300 (`#5EEAD4`) language dot natively from the operator brand configuration with zero hand edits, preserving `brand-check` compliance. Exact digests and layout metadata are recorded in `docs/images/.showcase.json`.
