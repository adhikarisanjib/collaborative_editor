from channels.generic.websocket import AsyncJsonWebsocketConsumer
from channels.db import database_sync_to_async

from django.core.cache import cache

from .models import Document


class EditorConsumer(AsyncJsonWebsocketConsumer):
    async def connect(self):
        self.room_name = self.scope['url_route']['kwargs']['room_name']
        self.room_group_name = f'editor_{self.room_name}'

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        # Get the document from the cache
        document_id = self.room_name.split('_')[-1]
        document_content = cache.get(f"doc_{document_id}")

        if document_content:
            
            # Send message to WebSocket
            await self.send_json({
                'type': 'load_content',
                'content': document_content
            })

        else:
            document_content = await get_document_content(document_id)
            cache.set(f"doc_{document_id}", document_content)

            # Send message to WebSocket
            await self.send_json({
                'type': 'load_content',
                'content': document_content
            })


    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    # Receive message from WebSocket
    async def receive_json(self, content):
        document_id = self.room_name.split('_')[-1]
        message_type = content['type']
        change_type = content['change_type']
        diff = content['diff']
        cursor_position = content['cursor_position']
        username = content['username']

        if message_type == 'update':
            
            # Update the cache
            cache_value = cache.get(f"doc_{document_id}")

            new_cache_value = await self.apply_text_edit(cache_value, diff, change_type, cursor_position)
            cache.set(f"doc_{document_id}", new_cache_value)

            # Send message to room group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'edited_content',
                    'diff': diff,
                    'change_type': change_type,
                    'cursor_position': cursor_position,
                    'username': username
                }
            )
        
    async def edited_content(self, event):
        diff = event['diff']
        change_type = event['change_type']
        cursor_position = event['cursor_position']
        username = event['username']

        # Send message to WebSocket
        await self.send_json({
            'type': 'updated_content',
            'diff': diff,
            'change_type': change_type,
            'cursor_position': cursor_position,
            'username': username
        })

    async def apply_text_edit(self, text, diff, change_type, cursor_position):
        if change_type.startswith("insert"):
        # Insert text at the exact cursor position
            new_text = text[:cursor_position] + diff + text[cursor_position:]
        elif change_type.startswith("delete"):
            # Remove only the affected part of the text
            new_text = text[:cursor_position] + text[cursor_position + len(diff):]
        else:
            return text  # No valid change type, return original text

        return new_text
    
@database_sync_to_async
def get_document_content(document_id):
    document = Document.objects.get(id=document_id)
    return document.content
    