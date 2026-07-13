from rest_framework.routers import DefaultRouter
from .views import USerView
from user import views

router=DefaultRouter()

router.register('user',views.USerView)

urlpatterns = router.urls
    

