"""
URL configuration for simple_voting project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path, include

from voting.views import indexView, votingView, createVotingView, votingCommentView, render_signup, render_login, \
    logout_v, profile, allVotingView, votingResultsView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/signup/', render_signup),
    path('accounts/login/', render_login),
    path('logout/', logout_v),
    path('profile/', profile),
    path('accounts/', include('django.contrib.auth.urls')),
    path('voting/', allVotingView.as_view()),
    path('voting/<int:id>/', votingView.as_view(), name="voting"),
    path('voting/<int:id>/results/', votingResultsView.as_view()),
    path('voting/<int:id>/comments/<int:page>/', votingCommentView.as_view()),
    path('profile/mkvoting/', createVotingView.as_view(), name="create"),
    path('', indexView.as_view(), name="index")
]
