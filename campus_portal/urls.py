from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('wellness/', include('wellness.urls')),
    path('pyqs/', include('pyqs.urls')),
    path('buggy/', include('buggy.urls')),
    path('helpgroup/', include('helpgroup.urls')),
    path('canteen/', include('canteen.urls')),
    path('chatbot/', include('chatbot.urls')),
    path('guestroom/', include('guestroom.urls')),
    path('attendance/', include('attendance.urls')),
    path('partnerfi/', include('partnerfi.urls')),
    path('projectext/', include('projectext.urls')),
    path('', RedirectView.as_view(url='/accounts/login/', permanent=False)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
