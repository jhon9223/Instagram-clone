"""
URL configuration for instgramhw project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from insta.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('home/', homefn, name='home'),
    path('register/', register_fn, name='register'),
    path('', login_fn, name='login'),
    path('logout/', logout_fn, name='logout'),
    path('welcome/', welcome_fn, name='welcome'),
    path('profilefn/', profilefn, name='profile'),
    path('editprofile/<int:id>/', editprofilefn, name='editprofile'),
    path('comment/<int:id>/', cmtviewfn, name='cmtview'),
    # path('addcmt/<int:id>/', addcmt, name='addcmt'),
    path('otherprofile/<int:id>/', otherprofile, name='otherprofile'),
    path('addprofile/', addprofile, name='addprofile'),
    path('addpost/', addpostfn, name='addpost'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
