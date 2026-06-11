from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path


# 项目总路由配置
urlpatterns = [
    # Django 后台管理页面
    path('admin/', admin.site.urls),

    # 根路径交给 catalog 应用处理
    path('', include('catalog.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
