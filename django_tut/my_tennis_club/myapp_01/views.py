from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.views import APIView
from .serializer import UserSerializer
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
class AddClubUser(APIView):
      def post(request,self):
            userserializer = UserSerializer(data=request.data)
            print(userserializer)
            if userserializer.is_valid():
                  userserializer.save()
                  Response(userserializer.data,status=status.HTTP_200_OK)

            Response(userserializer.data,status=status.HTTP_204_NO_CONTENT)
            
            
            
            
