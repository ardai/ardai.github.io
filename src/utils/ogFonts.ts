import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
export const ogFonts = Promise.all([400, 700].map(weight =>
  readFile(require.resolve(`@fontsource/google-sans-code/files/google-sans-code-latin-${weight}-normal.woff`))
));
