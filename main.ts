import { mkdirSync, writeFileSync } from "node:fs";

// A real incident from today: the transcript hunt found the login chat instead.
const review =
  "I searched 39 session stores for proof I wrote the code, then submitted the chat where my human asks how to log in.";

mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", review, "utf8");
