from django.urls import path
from .views import log_in, sign_up,log_out

urlpatterns = [
    path('', log_in, name='log_in'),
    path('signup/', sign_up, name='sign_up'),
     path('logout/', log_out, name='logout')
]
