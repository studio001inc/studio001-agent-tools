import { test } from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { fileURLToPath } from "node:url";
import TOOLS from "../src/tools.js";
import { CONNECTOR } from "../src/connector.js";

const ENTRY = fileURLToPath(new URL("../bin/stdio.mjs", import.meta.url));
const ACTOR_TOOL = CONNECTOR.actors[0].replace("/", "--");

// Runs the stdio entry with the given input lines and returns its stdout messages and exit code.
function run(lines) {
  const env = { ...process.env };
  delete env.APIFY_TOKEN;
  return new Promise((resolve, reject) => {
    const child = spawn(process.execPath, [ENTRY], { env, stdio: ["pipe", "pipe", "pipe"] });
    let out = "";
    let err = "";
    child.stdout.on("data", (d) => (out += d));
    child.stderr.on("data", (d) => (err += d));
    child.on("error", reject);
    child.on("close", (code) => {
      const messages = out.split("\n").filter(Boolean).map((l) => JSON.parse(l));
      resolve({ code, messages, err });
    });
    child.stdin.end(lines.map((l) => (typeof l === "string" ? l : JSON.stringify(l))).join("\n") + "\n");
  });
}

test("stdio answers initialize, tools/list and a tokenless Actor call without network", async () => {
  const { code, messages, err } = await run([
    { jsonrpc: "2.0", id: 1, method: "initialize", params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "0" } } },
    { jsonrpc: "2.0", method: "notifications/initialized" },
    { jsonrpc: "2.0", id: 2, method: "tools/list" },
    { jsonrpc: "2.0", id: 3, method: "tools/call", params: { name: ACTOR_TOOL, arguments: {} } },
    { jsonrpc: "2.0", id: 4, method: "ping" },
  ]);
  assert.equal(code, 0, err);
  const byId = new Map(messages.map((m) => [m.id, m]));
  assert.equal(messages.length, 4, "the notification gets no reply");
  assert.equal(byId.get(1).result.serverInfo.name, CONNECTOR.name);
  assert.equal(byId.get(1).result.protocolVersion, "2025-06-18");
  assert.equal(byId.get(2).result.tools.length, TOOLS.length);
  assert.equal(byId.get(3).result.isError, true);
  assert.match(byId.get(3).result.content[0].text, /Authorization: Bearer <APIFY_TOKEN>/);
  assert.deepEqual(byId.get(4).result, {});
});

test("stdio reports a malformed line as a JSON-RPC parse error and keeps going", async () => {
  const { code, messages } = await run(["{not json", { jsonrpc: "2.0", id: 7, method: "ping" }]);
  assert.equal(code, 0);
  const parse = messages.find((m) => m.error);
  assert.equal(parse.error.code, -32700);
  assert.equal(parse.id, null);
  assert.deepEqual(messages.find((m) => m.id === 7).result, {});
});
