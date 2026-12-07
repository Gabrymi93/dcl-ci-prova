// esbuild funziona senza rete dopo `npm rebuild` nel namespace.
const result = require("esbuild").transformSync("let a: number = 1", { loader: "ts" });
console.log("esbuild ok:", result.code.trim());
