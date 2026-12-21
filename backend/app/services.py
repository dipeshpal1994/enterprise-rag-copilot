from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    document_id: str
    tenant_id: str
    text: str


class RagService:
    def __init__(self) -> None:
        self._chunks: list[Chunk] = []

    def ingest(self, tenant_id: str, document_id: str, text: str) -> int:
        paragraphs = [part.strip() for part in re.split(r"\n\s*\n", text) if part.strip()]
        for index, paragraph in enumerate(paragraphs):
            digest = hashlib.sha256(f"{document_id}:{index}:{paragraph}".encode()).hexdigest()[:16]
            self._chunks.append(Chunk(digest, document_id, tenant_id, paragraph))
        return len(paragraphs)

    def query(self, tenant_id: str, question: str, top_k: int) -> dict[str, object]:
        terms = set(re.findall(r"[a-z0-9]+", question.casefold()))
        candidates: list[tuple[int, Chunk]] = []
        for chunk in self._chunks:
            if chunk.tenant_id != tenant_id:
                continue
            words = set(re.findall(r"[a-z0-9]+", chunk.text.casefold()))
            candidates.append((len(terms & words), chunk))
        ranked = [chunk for score, chunk in sorted(candidates, key=lambda item: item[0], reverse=True) if score > 0][
            :top_k
        ]
        if not ranked:
            return {"answer": "I do not have enough grounded evidence to answer.", "citations": [], "grounded": False}
        evidence = " ".join(chunk.text for chunk in ranked)
        return {
            "answer": f"Based on the indexed documents: {evidence}",
            "citations": [
                {"document_id": chunk.document_id, "chunk_id": chunk.chunk_id, "quote": chunk.text[:180]}
                for chunk in ranked
            ],
            "grounded": True,
        }
