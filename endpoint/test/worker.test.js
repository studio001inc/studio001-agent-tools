import { test, beforeEach, afterEach } from "node:test";
import assert from "node:assert/strict";
import worker, { upstreamUrl, anonymousUpstreamUrl } from "../src/index.js";
import TOOLS from "../src/tools.js";
import { CONNECTOR } from "../src/connector.js";

const BASE = "https://connector.test";
const TOKEN = "apify_api_TESTTOKEN0000000000000000000000";
const ACTOR_TOOLS = CONNECTOR.actors.map((a) => a.replace("/", "--"));
const ACCOUNT_TOOLS = TOOLS.map((t) => t.name).filter((n) => !CONNECTOR.noAccountTools.includes(n));

let realFetch;
let calls;
let pending;
const ctx = { waitUntil: (p) => pending.push(p) };

beforeEach(() => {
  realFetch = globalThis.fetch;
  calls = [];
  pending = [];
  globalThis.fetch = async () => {
    throw new Error("unexpected upstream call");
  };
});
afterEach(() => {
  globalThis.fetch = realFetch;
});

const rpc = (method, params, id = 1) => ({ jsonrpc: "2.0", id, method, ...(params ? { params } : {}) });

function post(body, headers = {}, path = "/mcp") {
  return new Request(`${BASE}${path}`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
      ...headers,
    },
    body: typeof body === "string" ? body : JSON.stringify(body),
  });
}

const call = (req, env = {}) => worker.fetch(req, env, ctx);

function mockUpstream({ initStatus = 200, initBody, callType = "text/event-stream" } = {}) {
  globalThis.fetch = async (url, init) => {
    const body = init.body ? JSON.parse(init.body) : null;
    calls.push({ url: String(url), method: init.method, headers: init.headers, body });
    if (init.method === "DELETE") return new Response(null, { status: 200 });
    if (body.method === "initialize") {
      if (initStatus !== 200) {
        return new Response(initBody, { status: initStatus, headers: { "Content-Type": "application/json" } });
      }
      return new Response('event: message\ndata: {"jsonrpc":"2.0","id":0,"result":{}}\n\n', {
        status: 200,
        headers: { "Content-Type": "text/event-stream", "mcp-session-id": "upstream-session-1" },
      });
    }
    if (body.method === "notifications/initialized") return new Response(null, { status: 202 });
    if (body.method === "tools/call") {
      const msg = { jsonrpc: "2.0", id: body.id, result: { content: [{ type: "text", text: "relayed ok" }] } };
      const text = callType === "text/event-stream" ? `event: message\ndata: ${JSON.stringify(msg)}\n\n` : JSON.stringify(msg);
      return new Response(text, {
        status: 200,
        headers: { "Content-Type": callType, "mcp-session-id": "upstream-session-1" },
      });
    }
    throw new Error(`unexpected upstream method ${body.method}`);
  };
}

test("connector identity matches the pinned catalog URL", () => {
  const selectors = CONNECTOR.upstreamTools.split(",");
  for (const actor of CONNECTOR.actors) assert.ok(selectors.includes(actor), `${actor} not in the pinned URL`);
  assert.equal(new Set(CONNECTOR.actors).size, CONNECTOR.actors.length);
  assert.ok(CONNECTOR.noAccountTools.includes("fetch-actor-details"));
  assert.equal(anonymousUpstreamUrl(), `https://mcp.apify.com/?tools=${CONNECTOR.noAccountTools.join(",")}`);
});

test("initialize answers without a token and negotiates the protocol", async () => {
  const res = await call(post(rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "t", version: "1" } })));
  assert.equal(res.status, 200);
  assert.match(res.headers.get("Content-Type"), /application\/json/);
  const msg = await res.json();
  assert.equal(msg.result.protocolVersion, "2025-06-18");
  assert.equal(msg.result.serverInfo.name, CONNECTOR.name);
  assert.equal(msg.result.serverInfo.version, CONNECTOR.version);
  assert.ok(msg.result.capabilities.tools);
  assert.match(msg.result.instructions, /Authorization: Bearer/);

  const old = await (await call(post(rpc("initialize", { protocolVersion: "1999-01-01" })))).json();
  assert.equal(old.result.protocolVersion, "2025-06-18");
  assert.equal(calls.length, 0);
});

test("tools/list returns the Apify tool snapshot without a token", async () => {
  const res = await call(post(rpc("tools/list")));
  assert.equal(res.status, 200);
  assert.match(res.headers.get("Content-Type"), /application\/json/);
  const msg = await res.json();
  assert.equal(msg.jsonrpc, "2.0");
  assert.equal(msg.id, 1);
  assert.deepEqual(msg.result.tools, TOOLS);
  const names = msg.result.tools.map((t) => t.name);
  for (const tool of [...CONNECTOR.noAccountTools, ...ACTOR_TOOLS]) assert.ok(names.includes(tool), `missing ${tool}`);
  assert.equal(new Set(names).size, names.length, "tool names must be unique");
  for (const t of msg.result.tools) {
    assert.equal(t.inputSchema.type, "object");
    assert.equal(t.execution, undefined, "task execution hints must be stripped");
  }
  const named = await (await call(post(rpc("tools/list", null, "req-7")))).json();
  assert.equal(named.id, "req-7");
  assert.equal(named.result.tools.length, TOOLS.length);
  assert.equal(calls.length, 0);
});

test("notifications and client responses get 202 with no body", async () => {
  const res = await call(post({ jsonrpc: "2.0", method: "notifications/initialized" }));
  assert.equal(res.status, 202);
  const reply = await call(post({ jsonrpc: "2.0", id: 9, result: {} }));
  assert.equal(reply.status, 202);
});

test("ping and empty capability lists answer locally", async () => {
  assert.deepEqual((await (await call(post(rpc("ping")))).json()).result, {});
  assert.deepEqual((await (await call(post(rpc("prompts/list")))).json()).result, { prompts: [] });
  assert.deepEqual((await (await call(post(rpc("resources/list")))).json()).result, { resources: [] });
  const unknown = await (await call(post(rpc("sampling/createMessage")))).json();
  assert.equal(unknown.error.code, -32601);
});

test("every account tool without a token returns a tool error that explains the header", async () => {
  assert.ok(ACCOUNT_TOOLS.includes("call-actor"));
  for (const tool of ACTOR_TOOLS) assert.ok(ACCOUNT_TOOLS.includes(tool));
  for (const tool of ACCOUNT_TOOLS) {
    const res = await call(post(rpc("tools/call", { name: tool, arguments: {} }, 5)));
    assert.equal(res.status, 200);
    const msg = await res.json();
    assert.equal(msg.id, 5);
    assert.equal(msg.result.isError, true);
    assert.match(msg.result.content[0].text, /Authorization: Bearer <APIFY_TOKEN>/);
  }
  assert.equal(calls.length, 0);
});

test("unknown tools are rejected before any upstream call", async () => {
  const msg = await (await call(post(rpc("tools/call", { name: "nope", arguments: {} })))).json();
  assert.equal(msg.error.code, -32602);
  assert.equal(calls.length, 0);
});

test("tools/call with a token is relayed to mcp.apify.com with the caller's token", async () => {
  mockUpstream();
  const req = post(rpc("tools/call", { name: ACTOR_TOOLS[0], arguments: { a: 1 }, task: { ttl: 1 } }, 42), {
    Authorization: `Bearer ${TOKEN}`,
  });
  const res = await call(req);
  assert.equal(res.status, 200);
  assert.match(res.headers.get("Content-Type"), /text\/event-stream/);
  assert.equal(res.headers.get("Mcp-Session-Id"), null, "upstream session must not leak to the client");
  const text = await res.text();
  assert.match(text, /relayed ok/);
  assert.match(text, /"id":42/);
  await Promise.all(pending);

  const [init, initialized, toolCall, del] = calls;
  assert.equal(init.url, upstreamUrl());
  assert.equal(init.body.method, "initialize");
  assert.equal(init.headers.Authorization, `Bearer ${TOKEN}`);
  assert.equal(initialized.body.method, "notifications/initialized");
  assert.equal(initialized.headers["Mcp-Session-Id"], "upstream-session-1");
  assert.equal(toolCall.body.id, 42);
  assert.equal(toolCall.body.params.name, ACTOR_TOOLS[0]);
  assert.deepEqual(toolCall.body.params.arguments, { a: 1 });
  assert.equal(toolCall.body.params.task, undefined);
  assert.equal(toolCall.headers["Mcp-Session-Id"], "upstream-session-1");
  assert.equal(del.method, "DELETE");
  assert.equal(calls.length, 4);
});

test("JSON upstream replies are passed through as JSON", async () => {
  mockUpstream({ callType: "application/json" });
  const res = await call(post(rpc("tools/call", { name: "call-actor", arguments: {} }, 3), { Authorization: `Bearer ${TOKEN}` }));
  assert.match(res.headers.get("Content-Type"), /application\/json/);
  const msg = await res.json();
  assert.equal(msg.id, 3);
  assert.equal(msg.result.content[0].text, "relayed ok");
});

test("no-account tools work without a token through Apify's no-account endpoint", async () => {
  for (const tool of CONNECTOR.noAccountTools) {
    mockUpstream();
    calls = [];
    const res = await call(post(rpc("tools/call", { name: tool, arguments: { actor: CONNECTOR.actors[0] } }, 7)));
    assert.match(await res.text(), /relayed ok/);
    await Promise.all(pending);
    assert.equal(calls[0].url, anonymousUpstreamUrl());
    for (const c of calls) assert.equal(c.headers.Authorization, undefined);
  }
});

test("a rejected token comes back as a tool error and is never echoed", async () => {
  mockUpstream({
    initStatus: 401,
    initBody: JSON.stringify({ error: "invalid_token", error_description: "Missing or invalid access token." }),
  });
  const res = await call(post(rpc("tools/call", { name: ACTOR_TOOLS[0], arguments: {} }, 8), { Authorization: `Bearer ${TOKEN}` }));
  const text = await res.text();
  assert.ok(!text.includes(TOKEN));
  const msg = JSON.parse(text);
  assert.equal(msg.result.isError, true);
  assert.match(msg.result.content[0].text, /HTTP 401: Missing or invalid access token/);
});

test("transport edges: GET 405, OPTIONS 204, parse error 400, batches", async () => {
  const get = await call(new Request(`${BASE}/mcp`, { headers: { Accept: "text/event-stream" } }));
  assert.equal(get.status, 405);
  const opt = await call(new Request(`${BASE}/mcp`, { method: "OPTIONS" }));
  assert.equal(opt.status, 204);
  assert.equal(opt.headers.get("Access-Control-Allow-Origin"), "*");
  assert.match(opt.headers.get("Access-Control-Allow-Headers"), /Authorization/);
  const bad = await call(post("{not json"));
  assert.equal(bad.status, 400);
  assert.equal((await bad.json()).error.code, -32700);
  const batch = await (await call(post([rpc("ping", null, 1), rpc("tools/list", null, 2), rpc("tools/call", { name: "fetch-actor-details" }, 3)]))).json();
  assert.equal(batch.length, 3);
  assert.equal(batch[1].result.tools.length, TOOLS.length);
  assert.equal(batch[2].error.code, -32600);
});

test("root serves a JSON card and POST on root is MCP", async () => {
  const card = await (await call(new Request(`${BASE}/`))).json();
  assert.equal(card.mcp.url, `${BASE}/mcp`);
  assert.equal(card.registryName, CONNECTOR.registryName);
  assert.equal(card.tools, TOOLS.length);
  assert.equal(card.actors.length, CONNECTOR.actors.length);
  for (const link of card.actors) assert.match(link, /\?fpr=fp2m8h$/);
  const res = await call(post(rpc("tools/list"), {}, "/"));
  assert.equal((await res.json()).result.tools.length, TOOLS.length);
});

test("glama.json is served only when a claim token is configured", async () => {
  const none = await call(new Request(`${BASE}/.well-known/glama.json`));
  assert.equal(none.status, 404);
  for (const path of ["/.well-known/glama.json", "/mcp/.well-known/glama.json"]) {
    const res = await call(new Request(`${BASE}${path}`), { GLAMA_CLAIM: "glama_claim_test" });
    assert.equal(res.status, 200);
    assert.deepEqual(await res.json(), { $schema: "https://glama.ai/mcp/schemas/connector.json", claim: "glama_claim_test" });
  }
});
