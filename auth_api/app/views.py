from django.shortcuts import render
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken

from app.serializers import UserSerializer
# Create your views here.


class Register(APIView):
    def post(self,request):
        serializer_instance=UserSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer_instance.errors,status=status.HTTP_400_BAD_REQUEST)



class Logout_jwt(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self,request):
        refresh_token=request.data['refresh']
        if(not(refresh_token)):
            return Response({"message":"Refresh token is required"},status=status.HTTP_400_BAD_REQUEST)

        else:
            try:
                refresh=RefreshToken(refresh_token)
                refresh.blacklist()
                return Response({"message":"logout successfully"},status=status.HTTP_200_OK)
            except:
                return Response({"message":"invalid or expired refresh token"},status=status.HTTP_400_BAD_REQUEST)


class GetUser(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self,request):
        u=request.user
        serializer_instance=UserSerializer(u)
        return Response(serializer_instance.data,status=status.HTTP_200_OK)

