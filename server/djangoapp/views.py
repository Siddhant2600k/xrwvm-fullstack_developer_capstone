
import logging
import json

from django.http import JsonResponse
from django.contrib.auth import login, authenticate, logout
from django.views.decorators.csrf import csrf_exempt

# Get an instance of a logger
logger = logging.getLogger(__name__)


# Login view
@csrf_exempt
def login_user(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        data = json.loads(request.body or '{}')
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    username = data.get('userName', '')
    password = data.get('password', '')

    user = authenticate(
        request,
        username=username,
        password=password
    )

    if user is not None:
        login(request, user)
        return JsonResponse({
            'userName': username,
            'status': 'Authenticated'
        })

    return JsonResponse({
        'userName': username,
        'status': 'Invalid credentials'
    }, status=401)


# Logout view
@csrf_exempt
def logout_request(request):
    if request.method == 'GET':
        logout(request)
        return JsonResponse({'userName': ''})

    return JsonResponse({'error': 'GET required'}, status=405)


# Registration view
@csrf_exempt
def registration(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)

    try:
        from django.contrib.auth.models import User

        data = json.loads(request.body or '{}')

        username = data.get('userName') or data.get('username', '')
        password = data.get('password', '')
        first_name = data.get('firstName', '')
        last_name = data.get('lastName', '')
        email = data.get('email', '')

        if not username or not password:
            return JsonResponse({
                'error': 'Username and password are required'
            }, status=400)

        if User.objects.filter(username=username).exists():
            return JsonResponse({
                'error': 'Username already exists'
            }, status=409)

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )

        return JsonResponse({
            'status': 'Account created',
            'userName': user.username
        }, status=201)

    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    except Exception as e:
        logger.exception('Registration failed')
        return JsonResponse({'error': str(e)}, status=500)
