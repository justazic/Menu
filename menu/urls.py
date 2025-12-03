from django.urls import path
from .views import menu_bosh_sahifa,kategoriyalar_royxati,kategoriya_taomlari,taom_detali

urlpatterns= [
    path('', menu_bosh_sahifa, name='menu_bosh_sahifa'),
    path('kategoriyalar/', kategoriyalar_royxati, name='kategoriyalar_royxati'),
    path('kategoriya/<int:kategoriya_id>/', kategoriya_taomlari, name='kategoriya_taomlari'),
    path('taom/<int:taom_id>/', taom_detali, name='taom_detali'),
]