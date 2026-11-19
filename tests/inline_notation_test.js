"use strict";
const assert = require("node:assert/strict");
global.window = {};
require("../_shared/js/inline-notation.js");
assert.equal(window.formatInlineNotation("D^(g) = f_seg(D; g)"), "\\(D^{(g)}\\) = \\(f_{\\mathrm{seg}}\\)(D; g)");
assert.equal(window.formatInlineNotation("m_{t-1}"), "\\(m_{t-1}\\)");
assert.equal(window.formatInlineNotation("\\(x_i\\)"), "\\(x_i\\)");
assert.equal(window.formatInlineNotation("lives_in and happened_on"), "lives_in and happened_on");
console.log("PASS: notation, existing TeX and non-math identifiers");
