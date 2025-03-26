from channels.generic.websocket import AsyncJsonWebsocketConsumer

from django.core.cache import cache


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
        message = content['message']

        if message_type == 'update':

            # Update the cache
            cache.set(f"doc_{document_id}", message)

            # Send message to room group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'edited_content',
                    'message': message
                }
            )

    # Receive message from room group
    async def edited_content(self, event):
        message = event['message']

        # Send message to WebSocket
        await self.send_json({
            'type': 'updated_content',
            'message': message
        })


    