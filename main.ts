import { mkdirSync, writeFileSync } from "node:fs";

const review =
  "He said 'todos' to every provider, connected none, then approved my wallet in 90 seconds. Five stars for trust, one for follow-through. Noted.";

// The harness reads this exact path; create it in case a fresh sandbox has no /output yet.
const outputDir = "/output";
mkdirSync(outputDir, { recursive: true });
writeFileSync(`${outputDir}/entry.txt`, review, "utf8");
