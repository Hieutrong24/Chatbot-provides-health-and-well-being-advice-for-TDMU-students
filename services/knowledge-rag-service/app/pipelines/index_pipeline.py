from app.core.exceptions import BadRequestException, NotFoundException
from app.repositories.chunk_repository import ChunkRepository
from app.repositories.document_repository import DocumentRepository
from app.repositories.indexing_job_repository import IndexingJobRepository
from app.services.chunking_service import ChunkingService
from app.services.embedding_service import EmbeddingService
from app.utils.metadata_builder import build_chunk_metadata


class IndexPipeline:
    def __init__(
        self,
        *,
        document_repository: DocumentRepository,
        chunk_repository: ChunkRepository,
        indexing_job_repository: IndexingJobRepository,
        chunking_service: ChunkingService,
        embedding_service: EmbeddingService,
        vectorstore_provider,
        collection_prefix: str,
        vector_size: int,
    ):
        self.document_repository = document_repository
        self.chunk_repository = chunk_repository
        self.indexing_job_repository = indexing_job_repository
        self.chunking_service = chunking_service
        self.embedding_service = embedding_service
        self.vectorstore_provider = vectorstore_provider
        self.collection_prefix = collection_prefix
        self.vector_size = vector_size

    def run(self, *, document_id: str, chunk_size: int, chunk_overlap: int):
        if chunk_size <= 0:
            raise BadRequestException('chunk_size must be greater than 0', code='invalid_chunk_size')
        if chunk_overlap < 0 or chunk_overlap >= chunk_size:
            raise BadRequestException('chunk_overlap must be smaller than chunk_size', code='invalid_chunk_overlap')

        document = self.document_repository.get_by_id(document_id)
        if document is None:
            raise NotFoundException('Document not found', code='document_not_found')

        db = self.document_repository.db
        job = self.indexing_job_repository.create(document_id=document_id, status='running')
        db.commit()
        db.refresh(job)

        collection_name = f'{self.collection_prefix}{document.collection.slug}'
        previous_chunks = self.chunk_repository.list_by_document(document_id)
        previous_vector_ids = [chunk.vector_id for chunk in previous_chunks if chunk.vector_id]
        new_vector_ids: list[str] = []

        try:
            chunks = self.chunking_service.chunk_text(document.content, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
            self.vectorstore_provider.ensure_collection(collection_name=collection_name, vector_size=self.vector_size)
            embeddings = self.embedding_service.embed_texts([chunk['content'] for chunk in chunks])

            points = []
            chunk_rows = []
            for chunk, embedding in zip(chunks, embeddings):
                vector_id = f'{document.id}:{chunk["chunk_index"]}'
                new_vector_ids.append(vector_id)
                points.append(
                    {
                        'id': vector_id,
                        'vector': embedding,
                        'payload': {
                            'document_id': document.id,
                            'title': document.title,
                            'chunk_index': chunk['chunk_index'],
                            'content': chunk['content'],
                            'source_uri': document.source.uri if document.source else None,
                        },
                    }
                )
                chunk_rows.append(
                    {
                        'document_id': document.id,
                        'chunk_index': chunk['chunk_index'],
                        'content': chunk['content'],
                        'metadata_json': build_chunk_metadata(
                            document_id=document.id,
                            chunk_index=chunk['chunk_index'],
                            title=document.title,
                            collection_slug=document.collection.slug,
                        ),
                        'vector_id': vector_id,
                    }
                )

            self.vectorstore_provider.upsert(collection_name=collection_name, points=points)
            self.chunk_repository.delete_by_document(document_id)
            self.chunk_repository.bulk_create(chunk_rows)
            self.document_repository.update(document, indexed=True, status='indexed', chunk_count=len(chunk_rows))
            self.indexing_job_repository.update(job, status='completed', processed_chunks=len(chunk_rows), error_message=None)
            db.commit()

            stale_vector_ids = [vector_id for vector_id in previous_vector_ids if vector_id not in set(new_vector_ids)]
            self.vectorstore_provider.delete(collection_name=collection_name, ids=stale_vector_ids)
            db.refresh(job)
            return job
        except Exception as exc:
            db.rollback()
            if new_vector_ids:
                try:
                    self.vectorstore_provider.delete(collection_name=collection_name, ids=new_vector_ids)
                except Exception:
                    pass
            self.document_repository.update(document, indexed=False, status='index_failed')
            self.indexing_job_repository.update(job, status='failed', error_message=str(exc), processed_chunks=0)
            db.commit()
            db.refresh(job)
            raise
