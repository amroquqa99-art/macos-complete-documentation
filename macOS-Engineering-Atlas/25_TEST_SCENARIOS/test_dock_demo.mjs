import assert from "node:assert/strict";
import test from "node:test";
import dock from "../26_INTERACTIVE_EXAMPLES/dock-kernel.js";

const { scaleForTile } = dock;

test("magnification is centered, symmetric and bounded by the support radius", () => {
  assert.equal(scaleForTile(0, 0, 2, 0.5), 1.5);
  assert.equal(scaleForTile(-1, 0, 2, 0.5), scaleForTile(1, 0, 2, 0.5));
  assert.equal(scaleForTile(2, 0, 2, 0.5), 1);
  assert.equal(scaleForTile(3, 0, 2, 0.5), 1);
  assert.equal(scaleForTile(0, 0, 2, 0), 1);
});
