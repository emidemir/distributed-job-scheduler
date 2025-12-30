# ========== DJANGO IMPORTS ==========
from django.shortcuts import render
from django.contrib.auth import get_user_model
from django.views.decorators.csrf import csrf_exempt

# ========== DRF IMPORTS ==========
from rest_framework.views import APIView 
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny

# ========== SIMPLEJWT IMPORTS ==========
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

def indexView(request):
    return render(request, 'index.html')

class BlacklistRefreshView(APIView):
    def post(self, request):
        token = RefreshToken(request.data.get('refresh'))
        token.blacklist()
        return Response("Success")

@api_view(['POST'])
@csrf_exempt
@permission_classes([AllowAny])
def signUp(request):
    if request.method == "POST":
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response({
                'message': 'Username and password are required!',
            }, status=status.HTTP_400_BAD_REQUEST)
        
        instance, created = User.objects.get_or_create(username=username)

        if not created:
            refresh = RefreshToken.for_user(instance)
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }, status=status.HTTP_201_CREATED)
            # return Response({
            #     'message': 'User already exists',
            # },status=status.HTTP_400_BAD_REQUEST)
        
        instance.set_password(password)
        instance.save()

        refresh = RefreshToken.for_user(instance)

        return Response({
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)

        
