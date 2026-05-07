from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CaptionViewSet

router = DefaultRouter()
router.register(r'captions', CaptionViewSet, basename='caption')

urlpatterns = [
    path('', include(router.urls)),
    path('generate/', CaptionViewSet.as_view({'post': 'generate'}), name='generate-caption'),
    path('save/', CaptionViewSet.as_view({'post': 'save_caption'}), name='save-caption'),
    path('history/', CaptionViewSet.as_view({'get': 'history'}), name='history'),
    path('delete/<int:pk>/', CaptionViewSet.as_view({'delete': 'delete_caption'}), name='delete-caption'),
    path('favorite/<int:pk>/', CaptionViewSet.as_view({'patch': 'toggle_favorite'}), name='toggle-favorite'),
]
