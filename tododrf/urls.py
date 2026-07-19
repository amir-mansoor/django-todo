from rest_framework import routers
from .views import *
from django.urls import include,path

router = routers.DefaultRouter()
router.register("todo",TodoViewSet)

urlpatterns = [
   path('', include(router.urls)),
]

