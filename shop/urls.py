from django.urls import path
from . import views

urlpatterns = [
      path('',views.home,name="home"),
      path('about/',views.about,name="about"),
      path('collections',views.collections,name="collections"),
      path('collections/<str:name>', views.collectionsview, name="collectionsview"),
      path('collections/<str:cname>/<str:pname>',views.productdetails,name="productdetails"),
      path('contact/',views.contact,name="contact"),
]

