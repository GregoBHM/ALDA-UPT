"""Mide la eliminación por API con SQLite o PostgreSQL y ChromaDB local."""

from uuid import uuid4

import chromadb
from sqlalchemy.orm import Session

import chroma_service
import models
from tests._measured_request import measured_request


def test_cp90_elimina_documento_y_fragmentos_en_menos_de_cinco_segundos(api, users, db, monkeypatch):
    chroma = chromadb.EphemeralClient()
    collection = chroma.create_collection(name=f"qa_{uuid4().hex}", embedding_function=None)
    monkeypatch.setattr(chroma_service, "_collection", collection)
    key = "knowledge_cp90"
    db.add(models.SystemConfig(key=key, value={"title": "Documento QA"}))
    db.commit()

    try:
        collection.add(
            ids=["fragmento-1", "fragmento-2", "conservar"],
            embeddings=[[1, 0, 0], [0, 1, 0], [0, 0, 1]],
            documents=["Material QA 1", "Material QA 2", "Otro documento"],
            metadatas=[{"doc_id": key}, {"doc_id": key}, {"doc_id": "otro"}],
        )
        with api(users["teacher"]) as client:
            result = measured_request(client, "DELETE", f"/api/teacher/knowledge/{key}", 5)
        assert result["message"]
        assert collection.get()["ids"] == ["conservar"]
        with Session(db.get_bind()) as verification:
            assert verification.query(models.SystemConfig).filter_by(key=key).first() is None
    finally:
        chroma.delete_collection(collection.name)
