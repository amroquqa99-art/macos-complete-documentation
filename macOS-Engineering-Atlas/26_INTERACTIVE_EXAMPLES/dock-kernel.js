"use strict";

function scaleForTile(center, pointer, radius, gain) {
  const distance = Math.min(Math.abs(pointer - center) / radius, 1);
  const weight = (1 - distance ** 2) ** 2;
  return 1 + gain * weight;
}

if (typeof module !== "undefined") {
  module.exports = { scaleForTile };
}
