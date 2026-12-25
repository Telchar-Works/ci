import { expect, test } from "bun:test";

test("runs in the selected project directory", () => {
  expect(require("./package.json").name).toBe("telchar-ci-fixture");
});
