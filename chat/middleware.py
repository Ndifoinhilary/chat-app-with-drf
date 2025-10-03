import jwt
from channels.db import database_sync_to_async
from channels.middleware import BaseMiddleware
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.utils.deprecation import MiddlewareMixin

User = get_user_model()

@database_sync_to_async
def get_user_from_jwt(token):
    print("=========user=============")
    try:
        print("Decoding jwt")
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=['HS256'])
        user_id = payload.get('user_id')
        print("User id: ", user_id)

        if not user_id:
            return AnonymousUser()

        user = User.objects.get(id=int(user_id))
        return user
    except (jwt.ExpiredSignatureError,jwt.InvalidSignatureError, User.DoesNotExist) as e:
        print(f"JWT auth failed: {e}")
        return AnonymousUser()



class JWTMiddleware(BaseMiddleware):
    print("========= jwt ============")

    def __init__(self, inner):
        self.inner = inner

    async def __call__(self, scope, receive, send):
        headers = dict(scope['headers'])
        print("headers: ", headers)

        if b'authorization' in headers:
            auth_header = headers[b"authorization"].decode()

            if auth_header.startswith('Bearer'):
                token = auth_header.split(' ')[1]
                print("token: ", token)
                scope['user'] = await get_user_from_jwt(token)

            else:
                scope['user'] = AnonymousUser()

        else:
            scope['user'] = AnonymousUser()

        return await super().__call__(scope, receive, send)