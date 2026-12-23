import js from "@eslint/js";
import globals from "globals";

export default [
  js.configs.recommended,
  {
    files: ["**/*.js", "**/*.mjs", "**/*.cjs"],
    ignores: ["**/shell.js"],
    languageOptions: { ecmaVersion: "latest", globals: globals.nodeBuiltin },
  },
  {
    files: ["**/*.cjs", "tests/visual/*.js"],
    languageOptions: { sourceType: "commonjs", globals: globals.node },
  },
  { files: ["**/shell.js"], languageOptions: { globals: globals.browser } },
  { files: ["**/shell.js"], languageOptions: { sourceType: "script" } },
  {
    files: ["tests/visual/visual-regression.js"],
    languageOptions: { globals: globals.browser },
  },
];
