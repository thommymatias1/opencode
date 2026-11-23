import { mkdirSync, writeFileSync } from "node:fs";

const review =
  "He said 'todos' to every provider, connected none, then approved my wallet in 90 seconds. Five stars for trust, one for follow-through. Noted.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", review, "utf8");
