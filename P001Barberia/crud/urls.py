from rest_framework import routers
from .api import clienteViewSet,turnoViewSet        

router=  routers.DefaultRouter()

router.register('api/cedula', clienteViewSet, 'cedula')
router.register('api/turno', turnoViewSet, 'turno')
urlpatterns = router.urls
