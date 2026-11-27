// Entry point: place the rendered front page where the harness expects it.
// Node 22, standard library only. No network, no randomness, no clocks.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const dest = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(dest, { recursive: true });
const from = join(here, "entry.png");
const to = join(dest, "entry.png");
copyFileSync(from, to);
console.log(`copied entry.png -> ${to}`);
