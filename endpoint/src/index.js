// Streamable HTTP MCP endpoint for the Studio 001 Apify Agent Tools connector.
//
// initialize, ping and tools/list are answered here without credentials, so
// directories and health checks can see the tools. tools/call is relayed to
// Apify's hosted MCP server (mcp.apify.com) with the caller's own Apify token,
// so every Actor run bills the caller's Apify account. No token is stored here.

import { CONNECTOR } from "./connector.js";
import TOOLS from "./tools.js";

const UPSTREAM = "https://mcp.apify.com/";
const UPSTREAM_PROTOCOL = "2025-06-18";
const SUPPORTED_PROTOCOLS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
// Tools that mcp.apify.com serves without an Apify account.
const NO_ACCOUNT_TOOLS = new Set(CONNECTOR.noAccountTools);
const NO_ACCOUNT_LIST = CONNECTOR.noAccountTools.join(", ");
const TOOL_NAMES = new Set(TOOLS.map((t) => t.name));
const MCP_PATHS = new Set(["/mcp", "/mcp/"]);
// The tool list is large, so it is serialized once per isolate instead of on every request.
const TOOLS_JSON = JSON.stringify({ tools: TOOLS });

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "GET, POST, DELETE, OPTIONS",
  "Access-Control-Allow-Headers":
    "Content-Type, Authorization, Accept, Mcp-Session-Id, MCP-Protocol-Version, Last-Event-ID",
  "Access-Control-Expose-Headers": "Mcp-Session-Id, MCP-Protocol-Version, WWW-Authenticate",
  "Access-Control-Max-Age": "86400",
};

export const upstreamUrl = () => `${UPSTREAM}?tools=${CONNECTOR.upstreamTools}`;
export const anonymousUpstreamUrl = () => `${UPSTREAM}?tools=${CONNECTOR.noAccountTools.join(",")}`;

const instructions = () =>
  `${CONNECTOR.title} lists its tools without credentials, and ${NO_ACCOUNT_LIST} also run ` +
  `without a token. Every other tool runs a Studio 001 Apify Actor or works in an Apify account, ` +
  `so connect with your own Apify API token in the header "Authorization: Bearer <APIFY_TOKEN>" ` +
  `(create one at https://console.apify.com/settings/integrations). Actor runs bill to your ` +
  `Apify account at the Actor's pay-per-event price; call fetch-actor-details first to read the ` +
  `input schema and pricing, and set maxTotalChargeUsd where the input offers it to cap spend. ` +
  `For Apify OAuth sign-in instead of a token, connect to ${upstreamUrl()}`;

const authHelp = (tool) =>
  `${tool} runs on your own Apify account, and this request carried no Apify API token. Add the ` +
  `HTTP header "Authorization: Bearer <APIFY_TOKEN>" to this connection (create a token at ` +
  `https://console.apify.com/settings/integrations?createApiToken=true&for=MCP) and call the ` +
  `tool again. Listing tools and ${NO_ACCOUNT_LIST} work without a token. To sign in with ` +
  `Apify OAuth instead, connect directly to ${upstreamUrl()}`;

function json(body, status = 200, extra = {}) {
  return new Response(typeof body === "string" ? body : JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json", ...CORS, ...extra },
  });
}

const empty = (status, extra = {}) => new Response(null, { status, headers: { ...CORS, ...extra } });
const rpcResult = (id, result) => ({ jsonrpc: "2.0", id, result });
const rpcError = (id, code, message) => ({ jsonrpc: "2.0", id: id ?? null, error: { code, message } });
const toolError = (id, text) => rpcResult(id, { content: [{ type: "text", text }], isError: true });
const toolsListText = (id) => `{"jsonrpc":"2.0","id":${JSON.stringify(id)},"result":${TOOLS_JSON}}`;

function bearer(request) {
  const value = request.headers.get("Authorization") || "";
  const match = /^Bearer\s+(\S+)\s*$/i.exec(value);
  return match ? match[1] : null;
}

function negotiate(requested) {
  return SUPPORTED_PROTOCOLS.includes(requested) ? requested : UPSTREAM_PROTOCOL;
}

// Methods answered locally. Returns a JSON-RPC response object.
function local(msg) {
  const { id, method, params } = msg;
  switch (method) {
    case "initialize":
      return rpcResult(id, {
        protocolVersion: negotiate(params && params.protocolVersion),
        capabilities: { tools: { listChanged: false } },
        serverInfo: {
          name: CONNECTOR.name,
          title: CONNECTOR.title,
          version: CONNECTOR.version,
          websiteUrl: CONNECTOR.repository,
        },
        instructions: instructions(),
      });
    case "ping":
    case "logging/setLevel":
      return rpcResult(id, {});
    case "tools/list":
      return rpcResult(id, { tools: TOOLS });
    case "resources/list":
      return rpcResult(id, { resources: [] });
    case "resources/templates/list":
      return rpcResult(id, { resourceTemplates: [] });
    case "prompts/list":
      return rpcResult(id, { prompts: [] });
    default:
      return rpcError(id, -32601, `Method not found: ${method}`);
  }
}

async function upstreamPost(url, token, body, session) {
  const headers = {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    "MCP-Protocol-Version": UPSTREAM_PROTOCOL,
  };
  if (token) headers.Authorization = `Bearer ${token}`;
  if (session) headers["Mcp-Session-Id"] = session;
  return fetch(url, { method: "POST", headers, body: JSON.stringify(body) });
}

function upstreamMessage(text) {
  // mcp.apify.com answers with JSON or with an SSE stream; take the last JSON payload.
  let last = null;
  for (const block of text.split(/\r?\n\r?\n/)) {
    const data = block
      .split(/\r?\n/)
      .filter((line) => line.startsWith("data:"))
      .map((line) => line.slice(5).trimStart())
      .join("\n");
    const candidate = data || block.trim();
    if (!candidate) continue;
    try {
      last = JSON.parse(candidate);
    } catch {
      /* not JSON */
    }
  }
  return last;
}

async function relayToolCall(msg, request, ctx) {
  const { id } = msg;
  const name = msg.params && msg.params.name;
  if (!TOOL_NAMES.has(name)) return json(rpcError(id, -32602, `Unknown tool: ${name}`));

  const token = bearer(request);
  if (!token && !NO_ACCOUNT_TOOLS.has(name)) return json(toolError(id, authHelp(name)));
  const url = token ? upstreamUrl() : anonymousUpstreamUrl();

  const init = await upstreamPost(url, token, {
    jsonrpc: "2.0",
    id: 0,
    method: "initialize",
    params: {
      protocolVersion: UPSTREAM_PROTOCOL,
      capabilities: {},
      clientInfo: { name: CONNECTOR.name, version: CONNECTOR.version },
    },
  });
  const initText = await init.text();
  if (init.status === 401 || init.status === 403) {
    let detail = `HTTP ${init.status}`;
    const parsed = upstreamMessage(initText);
    if (parsed && parsed.error_description) detail += `: ${parsed.error_description}`;
    return json(toolError(id, `Apify did not accept the token for ${name} (${detail}).`));
  }
  const session = init.headers.get("Mcp-Session-Id");
  if (!init.ok || !session) {
    return json(rpcError(id, -32603, `Apify MCP server did not start a session (HTTP ${init.status}).`));
  }
  await upstreamPost(url, token, { jsonrpc: "2.0", method: "notifications/initialized" }, session);

  // Run synchronously: this endpoint does not hold sessions, so task handles cannot be followed.
  const params = { ...msg.params };
  delete params.task;
  const call = await upstreamPost(url, token, { ...msg, params }, session);

  const headers = { ...CORS, "Content-Type": call.headers.get("Content-Type") || "application/json" };
  const close = () =>
    fetch(url, {
      method: "DELETE",
      headers: { "Mcp-Session-Id": session, ...(token ? { Authorization: `Bearer ${token}` } : {}) },
    }).catch(() => {});
  if (!call.body) {
    if (ctx) ctx.waitUntil(close());
    return new Response(null, { status: call.status, headers });
  }
  const { readable, writable } = new TransformStream();
  const piped = call.body.pipeTo(writable).then(close, close);
  if (ctx) ctx.waitUntil(piped);
  return new Response(readable, { status: call.status, headers });
}

async function handleMcp(request, ctx) {
  if (request.method === "GET") {
    return json(rpcError(null, -32000, "Use POST. This endpoint does not open SSE streams."), 405, {
      Allow: "POST, OPTIONS",
    });
  }
  if (request.method === "DELETE") return empty(405, { Allow: "POST, OPTIONS" });
  if (request.method !== "POST") return empty(405, { Allow: "POST, OPTIONS" });

  let body;
  try {
    body = await request.json();
  } catch {
    return json(rpcError(null, -32700, "Parse error"), 400);
  }

  if (Array.isArray(body)) {
    const out = [];
    for (const msg of body) {
      if (!msg || typeof msg !== "object" || msg.id === undefined || !msg.method) continue;
      out.push(
        msg.method === "tools/call"
          ? rpcError(msg.id, -32600, "Send tools/call on its own, not in a batch.")
          : local(msg),
      );
    }
    return out.length ? json(out) : empty(202);
  }
  if (!body || typeof body !== "object" || body.jsonrpc !== "2.0") {
    return json(rpcError(null, -32600, "Invalid Request"), 400);
  }
  if (!body.method || body.id === undefined || body.id === null) return empty(202);
  if (body.method === "tools/call") return relayToolCall(body, request, ctx);
  if (body.method === "tools/list") return json(toolsListText(body.id));
  return json(local(body));
}

export async function handle(request, env = {}, ctx = undefined) {
  const { pathname } = new URL(request.url);
  if (request.method === "OPTIONS") return empty(204);

  if (pathname === "/.well-known/glama.json" || pathname === "/mcp/.well-known/glama.json") {
    if (!env.GLAMA_CLAIM) return empty(404);
    return json({ $schema: "https://glama.ai/mcp/schemas/connector.json", claim: env.GLAMA_CLAIM });
  }
  if (MCP_PATHS.has(pathname)) return handleMcp(request, ctx);
  if (pathname === "/" && request.method === "POST") return handleMcp(request, ctx);
  if (pathname === "/" && (request.method === "GET" || request.method === "HEAD")) {
    const origin = new URL(request.url).origin;
    return json({
      name: CONNECTOR.name,
      title: CONNECTOR.title,
      description: CONNECTOR.description,
      version: CONNECTOR.version,
      mcp: { transport: "streamable-http", url: `${origin}/mcp` },
      auth:
        `Tool listing is open, and ${NO_ACCOUNT_LIST} run without a token. ` +
        "Other tools need your Apify API token as Authorization: Bearer <token>.",
      tools: TOOLS.length,
      apifyOAuthUrl: upstreamUrl(),
      actors: CONNECTOR.actors.map((a) => `https://apify.com/${a}?fpr=fp2m8h`),
      website: CONNECTOR.website,
      repository: CONNECTOR.repository,
      registryName: CONNECTOR.registryName,
    });
  }
  return json({ error: "not_found", mcp: "/mcp" }, 404);
}

export default {
  fetch: (request, env, ctx) => handle(request, env, ctx),
};
