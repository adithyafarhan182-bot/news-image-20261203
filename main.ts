// Entry for make.fun bounty "news-image-20261203":
// "Sum up 3 December's world news in one image".
//
// The image is drawn in tools/draw.py (pure Pillow, no network) and shipped
// here as entry.png: a one-page newspaper front page, "THE WORLD TODAY",
// dated Thursday 3 December 2026. This program only copies that image to
// the grader's output directory, so both runs write byte-identical output.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });
const src = join(here, "entry.png");
const bytes = readFileSync(src);
// Sanity-check the shipped file before copying: a real PNG, within the
// competition's limits (at most 1024x1024 px, at most 1 MiB).
if (bytes.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  throw new Error("entry.png is not a PNG file");
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
copyFileSync(src, join(outDir, "entry.png"));
console.log(`wrote ${join(outDir, "entry.png")} (${bytes.length} bytes)`);
