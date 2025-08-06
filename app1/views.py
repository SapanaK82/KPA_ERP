from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import WheelSpecification
from .serializers import WheelSpecificationSerializer
# from rest_framework.generics import ListAPIView
from django.db.models import Q


# Create your views here.

class WheelSpecificationCreateView(APIView):
    def post(self, request):
        serializer = WheelSpecificationSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            data = serializer.data
            return Response({
                "succuss" : True,
                "massage" : "Wheel specification submitted successfully.",
                "data" : {
                    "formNumber" : data['formNumber'],
                    "submittedBy" : data['submittedBy'],
                    "submittedDate" : data['submittedDate'],
                    "status" : data['status']
                }
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class WheelspecificationListView(APIView):
    def get(self, request):
        form_number = request.GET.get('formNumber')
        submitted_by = request.GET.get('submittedBy')
        submitted_date = request.GET.get('submittedDate')

        # Build Q filters dynamically
        q_filters = Q()
        if form_number:
            q_filters |= Q(formNumber=form_number)
        if submitted_by:
            q_filters |= Q(submittedBy=submitted_by)
        if submitted_date:
            q_filters |= Q(submittedDate=submitted_date)

        queryset = WheelSpecification.objects.filter(q_filters)
        serializer = WheelSpecificationSerializer(queryset, many=True)
        return Response({
            "success": True,
            "message": "Filtered wheel specification forms fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)

class WheelSpecificationAllView(APIView):
    def get(self, request):
        queryset = WheelSpecification.objects.all()
        serializer = WheelSpecificationSerializer(queryset, many=True)
        return Response({
            "success": True,
            "message": "Filtered wheel specification forms fetched successfully.",
            "data": serializer.data
        }, status=status.HTTP_200_OK)
    

 