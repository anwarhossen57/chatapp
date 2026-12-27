from django.urls import path
from massanger.views import home, about_user, features, services, contact, products, d_data, del_data,p_update

urlpatterns = [
    path("", home, name='home'),
    path("about/", about_user, name='about'),
    path("features/", features, name='features'),
    path("services/", services, name='services'),
    path("contact/", contact, name='contact'),
    path("products/", products, name='prod'),
    path("products_data/", d_data, name='d_data'),
    path("products_delete/<int:pk>/", del_data, name='del_data'),
    path("products_update/<int:pk>/", p_update, name='p_update'),

]
