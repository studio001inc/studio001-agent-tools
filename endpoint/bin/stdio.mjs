#!/usr/bin/env node
// Stdio transport for the same MCP handler the Cloudflare Worker serves over HTTP.
//
// Clients that start a local process (and Glama's build checks) send one JSON-RPC
// message per line on stdin and read the replies on stdout. initialize and
// tools/list need no credentials. tools/call is relayed to mcp.apify.com with
// APIFY_TOKEN as the Bearer token, so every Actor run bills the caller's own
// Apify account. Diagnostics go to stderr only.

import { createInterface } from "node:readline";
import { handle } from "../src/index.js";

const token = (process.env.APIFY_TOKEN || "").trim();
const pending = new Set();

function track(promise) {
  const p = Promise.resolve(promise).catch(() => {});
  pending.add(p);
  p.finally(() => pending.delete(p));
  return p;
}

const ctx = { waitUntil: track };
const send = (msg) => process.stdout.write(`${JSON.stringify(msg)}\n`);

// The handler answers with JSON (one message or a batch) or relays an SSE stream.
function messages(text, type) {
  if (!text.trim()) return [];
  if (type.includes("text/event-stream")) {
    const out = [];
    for (const block of text.split(/\r?\n\r?\n/)) {
      const data = block
        .split(/\r?\n/)
        .filter((line) => line.startsWith("data:"))
        .map((line) => line.slice(5).trimStart())
        .join("\n");
      if (!data) continue;
      try {
        out.push(JSON.parse(data));
      } catch {
        /* not a JSON-RPC payload */
      }
    }
    return out;
  }
  try {
    const parsed = JSON.parse(text);
    return Array.isArray(parsed) ? parsed : [parsed];
  } catch {
    return [];
  }
}

async function dispatch(line) {
  let id = null;
  try {
    id = JSON.parse(line).id ?? null;
  } catch {
    /* the handler answers parse errors itself */
  }
  const headers = { "Content-Type": "application/json", Accept: "application/json, text/event-stream" };
  if (token) headers.Authorization = `Bearer ${token}`;
  try {
    const request = new Request("http://stdio.local/mcp", { method: "POST", headers, body: line });
    const response = await handle(request, {}, ctx);
    for (const msg of messages(await response.text(), response.headers.get("Content-Type") || "")) send(msg);
  } catch (err) {
    process.stderr.write(`${(err && err.stack) || err}\n`);
    if (id !== null) send({ jsonrpc: "2.0", id, error: { code: -32603, message: String((err && err.message) || err) } });
  }
}

const lines = createInterface({ input: process.stdin, crlfDelay: Infinity });
lines.on("line", (line) => {
  if (line.trim()) track(dispatch(line));
});
lines.on("close", async () => {
  while (pending.size) await Promise.all([...pending]);
  process.exit(0);
});
