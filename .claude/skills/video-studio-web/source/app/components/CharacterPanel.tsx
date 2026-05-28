"use client";

import { useState } from "react";

export interface CharacterCard {
  id: string;
  name: string;
  description: string;
  reference_image_url?: string;
  tags?: string[];
  created: string;
}

export function CharacterPanel({
  characters,
  onCreate,
  onDelete,
}: {
  characters: CharacterCard[];
  onCreate: (c: Omit<CharacterCard, "id" | "created">) => Promise<void>;
  onDelete: (id: string) => Promise<void>;
}) {
  const [open, setOpen] = useState(false);
  const [draftName, setDraftName] = useState("");
  const [draftDesc, setDraftDesc] = useState("");
  const [draftRef, setDraftRef] = useState("");

  const submit = async () => {
    if (!draftName.trim()) return;
    await onCreate({
      name: draftName.trim(),
      description: draftDesc.trim(),
      reference_image_url: draftRef.trim() || undefined,
      tags: [],
    });
    setDraftName("");
    setDraftDesc("");
    setDraftRef("");
    setOpen(false);
  };

  return (
    <aside
      className="card flex flex-col p-4 gap-3"
      style={{ minHeight: "200px" }}
    >
      <div className="flex items-center justify-between">
        <h2 className="text-sm font-medium">角色卡 · {characters.length}</h2>
        <button
          className="btn btn-ghost text-xs"
          onClick={() => setOpen(!open)}
        >
          {open ? "✕ 收起" : "＋ 新建"}
        </button>
      </div>

      {open && (
        <div className="card-sunken p-3 flex flex-col gap-2">
          <input
            className="field-input"
            placeholder="名称(如:贝水)"
            value={draftName}
            onChange={(e) => setDraftName(e.target.value)}
          />
          <textarea
            className="field-textarea"
            rows={3}
            placeholder="一段长描述(年龄/外貌/服装/神态)。生成时会自动拼进英文 prompt"
            value={draftDesc}
            onChange={(e) => setDraftDesc(e.target.value)}
          />
          <input
            className="field-input"
            placeholder="参考图 URL(可选,推荐用 generate_image 出一张)"
            value={draftRef}
            onChange={(e) => setDraftRef(e.target.value)}
          />
          <div className="flex gap-2">
            <button
              className="btn btn-primary text-xs flex-1"
              onClick={submit}
              disabled={!draftName.trim()}
            >
              保存
            </button>
            <button
              className="btn text-xs"
              onClick={() => setOpen(false)}
            >
              取消
            </button>
          </div>
        </div>
      )}

      {characters.length === 0 ? (
        <p className="text-xs" style={{ color: "var(--ink-soft)" }}>
          还没有角色卡。建一个常用主角的卡片后,后续生成会自动把描述拼进 prompt 保持一致性。
        </p>
      ) : (
        <ul className="flex flex-col gap-2">
          {characters.map((c) => (
            <li key={c.id} className="card-sunken p-2.5 flex gap-2">
              {c.reference_image_url && (
                // eslint-disable-next-line @next/next/no-img-element
                <img
                  src={c.reference_image_url}
                  alt={c.name}
                  className="w-12 h-12 object-cover rounded border shrink-0"
                  style={{ borderColor: "var(--border)" }}
                />
              )}
              <div className="flex-1 min-w-0">
                <div className="flex items-center justify-between gap-2">
                  <span className="text-sm font-medium truncate">{c.name}</span>
                  <button
                    className="text-xs"
                    style={{ color: "var(--ink-soft)" }}
                    title="删除"
                    onClick={() => onDelete(c.id)}
                  >
                    ✕
                  </button>
                </div>
                <p
                  className="text-[11px] mt-0.5 line-clamp-2"
                  style={{ color: "var(--ink-soft)" }}
                  title={c.description}
                >
                  {c.description || "(无描述)"}
                </p>
              </div>
            </li>
          ))}
        </ul>
      )}
    </aside>
  );
}
