class IndexingWorker:
    def __init__(self, pipeline):
        self.pipeline = pipeline

    def run(self, document_id: str, chunk_size: int, chunk_overlap: int):
        return self.pipeline.run(document_id=document_id, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
