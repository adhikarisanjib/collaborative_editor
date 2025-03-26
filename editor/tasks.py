from django.core.cache import cache

from celery import shared_task

from .models import Document


@shared_task
def sync_redis_to_db(_):
    documents = cache.keys("doc_*")
    for doc in documents:
        document_id = doc.split("_")[-1]
        try:
            Document.objects.update_or_create(
                id=document_id,
                defaults={"content": cache.get(doc)}
            )
        except Exception as e:
            print(f"Error syncing document {document_id} to DB: {e}")
            
        print(f"Document {document_id} synced to DB")
        