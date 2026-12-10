import logging
#  logged e
def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )
# 2026-12-10 14:32:05,123 | INFO | app.rag.workflow | KB evidence grade → GOOD
# 2026-12-10 14:32:06,456 | ERROR | app.rag.workflow | Pinecone query failed: timeout