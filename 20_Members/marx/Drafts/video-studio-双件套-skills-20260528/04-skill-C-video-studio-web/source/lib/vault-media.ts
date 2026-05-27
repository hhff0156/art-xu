/**
 * vault-media MCP HTTP client.
 *
 * Protocol:
 *   1. POST initialize -> response header mcp-session-id
 *   2. POST notifications/initialized (no id)
 *   3. POST tools/call -> SSE response (single final message)
 *
 * The endpoint is long-blocking for video generation (30-180s). We rely on
 * Node's fetch to hold the connection. Caller should set an AbortSignal for safety.
 */

import { getMcpCreds } from "./config";

const MCP_HEADERS_BASE = {
  "Content-Type": "application/json",
  Accept: "application/json, text/event-stream",
};

async function initSession(): Promise<{ url: string; auth: string; sessionId: string }> {
  const { url, auth } = getMcpCreds();
  const initRes = await fetch(url, {
    method: "POST",
    headers: { ...MCP_HEADERS_BASE, Authorization: auth },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 1,
      method: "initialize",
      params: {
        protocolVersion: "2024-11-05",
        capabilities: {},
        clientInfo: { name: "video-studio-web", version: "0.1" },
      },
    }),
  });
  const sessionId = initRes.headers.get("mcp-session-id");
  if (!sessionId) {
    const body = await initRes.text();
    throw new Error(`MCP initialize failed: no mcp-session-id header. Body: ${body.slice(0, 400)}`);
  }
  // Drain init body to release the connection
  await initRes.text();

  // Send notifications/initialized — required handshake step
  await fetch(url, {
    method: "POST",
    headers: { ...MCP_HEADERS_BASE, Authorization: auth, "mcp-session-id": sessionId },
    body: JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized" }),
  });

  return { url, auth, sessionId };
}

/**
 * Call a vault-media tool. Returns the raw text content of the result
 * (which usually contains a markdown image link or <video> tag with the COS URL).
 *
 * @param toolName  one of generate_image | edit_image | text_to_video | image_to_video | veo_text_to_video
 * @param args      tool arguments (see README/vault-media docs)
 * @param signal    optional AbortSignal for client-cancellation
 * @returns         raw text from the tool (caller extracts URLs)
 */
export async function callMcpTool(
  toolName: string,
  args: Record<string, unknown>,
  signal?: AbortSignal,
): Promise<string> {
  const { url, auth, sessionId } = await initSession();

  const res = await fetch(url, {
    method: "POST",
    headers: { ...MCP_HEADERS_BASE, Authorization: auth, "mcp-session-id": sessionId },
    body: JSON.stringify({
      jsonrpc: "2.0",
      id: 2,
      method: "tools/call",
      params: { name: toolName, arguments: args },
    }),
    signal,
  });

  if (!res.ok && res.status !== 200) {
    const body = await res.text();
    throw new Error(`MCP tools/call HTTP ${res.status}: ${body.slice(0, 400)}`);
  }

  const text = await res.text();
  // SSE response: lines like "event: message" and "data: {jsonrpc:...}"
  const messages: unknown[] = [];
  for (const line of text.split("\n")) {
    if (!line.startsWith("data:")) continue;
    const body = line.slice(5).trim();
    if (!body || !body.startsWith("{")) continue;
    try {
      messages.push(JSON.parse(body));
    } catch {
      /* ignore */
    }
  }

  // Find the result message (id === 2)
  type McpMsg = {
    id?: number;
    error?: { message?: string };
    result?: {
      isError?: boolean;
      content?: Array<{ type: string; text?: string }>;
      structuredContent?: { result?: string };
    };
  };
  const msg = messages.find((m): m is McpMsg => typeof m === "object" && m !== null && (m as McpMsg).id === 2);
  if (!msg) {
    throw new Error(`MCP tools/call: no result message. Raw: ${text.slice(0, 400)}`);
  }
  if (msg.error) {
    throw new Error(`MCP tools/call error: ${msg.error.message ?? JSON.stringify(msg.error)}`);
  }
  if (msg.result?.isError) {
    const errText = msg.result.content?.find((c) => c.type === "text")?.text ?? "unknown error";
    throw new Error(`Tool error: ${errText}`);
  }
  // Prefer structuredContent.result (newer FastMCP) over content[].text
  if (msg.result?.structuredContent?.result) {
    return msg.result.structuredContent.result;
  }
  const textContent = msg.result?.content
    ?.filter((c) => c.type === "text" && typeof c.text === "string")
    .map((c) => c.text as string)
    .join("\n");
  if (!textContent) {
    throw new Error(`MCP result missing text content: ${JSON.stringify(msg.result).slice(0, 400)}`);
  }
  return textContent;
}

/**
 * Extract a single media URL (image or video) from a tool's text response.
 * vault-media returns things like:
 *   - "![](https://trbucket-...cos.../foo.png)"
 *   - "<video controls src=\"https://...mp4\">"
 * We grep for the first http(s) URL ending in a known media extension.
 */
export function extractMediaUrl(text: string): string | null {
  const m = text.match(/https?:\/\/\S+?\.(?:png|jpg|jpeg|webp|mp4|webm|gif)/i);
  return m ? m[0] : null;
}

/** Probe MCP server health by listing its tools. */
export async function listMcpTools(): Promise<string[]> {
  const { url, auth, sessionId } = await initSession();
  const res = await fetch(url, {
    method: "POST",
    headers: { ...MCP_HEADERS_BASE, Authorization: auth, "mcp-session-id": sessionId },
    body: JSON.stringify({ jsonrpc: "2.0", id: 2, method: "tools/list" }),
  });
  const text = await res.text();
  for (const line of text.split("\n")) {
    if (!line.startsWith("data:")) continue;
    const body = line.slice(5).trim();
    try {
      const obj = JSON.parse(body);
      if (obj.id === 2 && obj.result?.tools) {
        return obj.result.tools.map((t: { name: string }) => t.name);
      }
    } catch {
      /* ignore */
    }
  }
  throw new Error(`MCP tools/list: no result. Raw: ${text.slice(0, 400)}`);
}
