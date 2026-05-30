/**
 * GET    /api/characters       — list all
 * POST   /api/characters       — create or update one (upsert by id)
 * DELETE /api/characters?id=X  — delete
 */
import { NextResponse } from "next/server";
import { loadCharacters, saveCharacters, type CharacterCard } from "@/lib/vault";
import { randomUUID } from "node:crypto";

export const dynamic = "force-dynamic";

export async function GET() {
  try {
    return NextResponse.json({ characters: loadCharacters() });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message, characters: [] });
  }
}

export async function POST(req: Request) {
  let body: Partial<CharacterCard>;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "invalid JSON" }, { status: 400 });
  }
  if (!body.name) {
    return NextResponse.json({ error: "name required" }, { status: 400 });
  }
  const list = loadCharacters();
  const id = body.id ?? `ch_${randomUUID().slice(0, 8)}`;
  const card: CharacterCard = {
    id,
    name: body.name,
    description: body.description ?? "",
    reference_image_url: body.reference_image_url,
    tags: body.tags ?? [],
    created: body.created ?? new Date().toISOString(),
  };
  const idx = list.findIndex((c) => c.id === id);
  if (idx >= 0) list[idx] = card;
  else list.push(card);

  try {
    await saveCharacters(list);
    return NextResponse.json({ character: card });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}

export async function DELETE(req: Request) {
  const url = new URL(req.url);
  const id = url.searchParams.get("id");
  if (!id) return NextResponse.json({ error: "id required" }, { status: 400 });
  const list = loadCharacters().filter((c) => c.id !== id);
  try {
    await saveCharacters(list);
    return NextResponse.json({ deleted: id });
  } catch (e) {
    return NextResponse.json({ error: (e as Error).message }, { status: 500 });
  }
}
