from django.core.cache import cache

# Create your views here.
from rest_framework import viewsets
from rest_framework.generics import CreateAPIView, DestroyAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from  accounts.permissions import IsAdmin
from  services.serializers import CategorySerializer, ServiceSerializer, ServiceRequestSerializer, AdminServiceRequestSerializer
from services.models import BookingModel, CategoryModel, ServiceModel

# Create your views here.

class CategoryView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdmin]  
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer
    
    
    def perform_create(self, serializer):
        serializer.save()
        cache.delete("service_-category_list")  # Invalidate the cache when a new category is created
    def perform_update(self, serializer):
        serializer.save()
        cache.delete("service_-category_list")  # Invalidate the cache when a category is updated
    def perform_destroy(self, instance):
        instance.delete()
        cache.delete("service_-category_list")  # Invalidate the cache when a category is deleted

class CategoryListView(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]  
    queryset = CategoryModel.objects.all()
    serializer_class = CategorySerializer
    
    def list(self, request, *args, **kwargs):
        cache_key = "service_-category_list"
        cached_data = cache.get(cache_key)
        if cached_data:
            return Response(cached_data, status=status.HTTP_200_OK)
        
        response = super().list(request, *args, **kwargs) 
        cache.set(cache_key, response.data, timeout=60 * 60)  # Cache for 1 hour
        return response
       

class ServiceView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdmin]  
    queryset = ServiceModel.objects.all()
    serializer_class = ServiceSerializer
    
    def list(self, request, *args, **kwargs):
        cache_key = "service_list"
        cached_data = cache.get(cache_key)
        
        if cached_data:
            return Response(cached_data, status=status.HTTP_200_OK)
        response = super().list(request, *args, **kwargs)
        cache.set(cache_key, response.data, timeout = 60*60)  # Cache for 1 hour
        return response
    
    
    def perform_create(self, serializer):
        serializer.save()
        cache.delete("service_list")  # Invalidate the cache when a new service is created
    def perform_update(self, serializer):
        serializer.save()
        cache.delete("service_list")  # Invalidate the cache when a service is updated
        
    def perform_destroy(self, instance):
        instance.delete()
        cache.delete("service_list")  # Invalidate the cache when a service is deleted


class CreateServiceRequestView(CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ServiceRequestSerializer
    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

class ServiceRequestView(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsAdmin]
    queryset = BookingModel.objects.select_related('customer', 'engineer', 'service', 'service__category').all()
    serializer_class = AdminServiceRequestSerializer
   

class DeleteServicerequest(DestroyAPIView):
    permission_classes = [IsAuthenticated, IsAdmin]
    queryset = BookingModel.objects.all()
    lookup_field = 'id'
    def get_queryset(self):
        return BookingModel.objects.filter(customer=self.request.user)
    
    # this is for the client
class ServiceRequestListView(viewsets.ReadOnlyModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ServiceRequestSerializer

    def get_queryset(self):
        return BookingModel.objects.filter(customer=self.request.user).select_related('service', 'service__category')