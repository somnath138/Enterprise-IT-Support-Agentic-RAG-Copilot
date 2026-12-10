import uvicorn

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8080, reload=True)

# from app.core.config import Settings, get_settings

# Settings = get_settings()

# print(f"App Name: {Settings.app_name}")


# from app.services.ingestion import load_file,chunk_documents
# from app.rag.vectorstore import add_documents

# from pathlib import Path

# docs = load_file(Path("data/sample_kb/company_it_handbook.md"))

# chunks=chunk_documents(docs)

# add_documents(chunks)

# print(chunks)
# print(len(chunks))