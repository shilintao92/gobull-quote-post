// GoBull.ai waitlist quote-post entry for make.fun.
// The entry is the public X post named in POST.json; this program only
// validates that address and copies POST.json to the output directory,
// where the house reads it and then reads the post itself from X.
import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const botDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const post = JSON.parse(readFileSync(join(botDir, "POST.json"), "utf8")) as {
  url?: unknown;
};
const url = typeof post.url === "string" ? post.url.trim() : "";
const match =
  /^https:\/\/(?:www\.|mobile\.)?(?:x\.com|twitter\.com)\/([A-Za-z0-9_]{1,15})\/status\/([0-9]+)$/.exec(
    url,
  );
if (!match) {
  console.error(`POST.json url is not an X status address: ${url}`);
  process.exit(1);
}
const [, handle, statusId] = match;

mkdirSync(outputDir, { recursive: true });
copyFileSync(join(botDir, "POST.json"), join(outputDir, "POST.json"));
console.log(`POST.json copied to ${outputDir}: @${handle} status ${statusId}`);
console.log(url);
