from rest_framework import routers
from .views import StudentAPI
router = routers.DefaultRouter()
router.register(r'studentapi',StudentAPI,basename='studs')
urlpatterns=router.urls