from django.contrib import admin

from voting.models import Voting, Comment

# Register your models here.
admin.site.register(Voting)
admin.site.register(Comment)