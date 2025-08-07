import json

import django.core.serializers
import django.core.serializers
from django.contrib.auth import logout, login, get_user, get_user_model
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.http import HttpResponseBadRequest, HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import TemplateView

from voting import forms
from voting.models import Voting, Comment


def render_signup(request):
    form = forms.UserCreationForm

    if request.method == "POST":
        get_username = request.POST.get('username')
        get_password = request.POST.get('password')

        user = User.objects.create_user(username=get_username, password=get_password)
        user.save()
        login(request, user)

    return render(request, "registration/signup.html", {"user_reg": form})


def render_login(request):
    form = AuthenticationForm
    context = {
        "user_log": form,
        "errors": False,
        "errorsv": []
    }

    if request.method == "POST":
        get_username = request.POST.get('username')
        get_password = request.POST.get('password')
        try:
            user = User.objects.get_by_natural_key(get_username)
        except Exception as e:
            context["errors"] = True
            context["errorsv"].append(str(e))
            return render(request, "registration/login.html", context)

        login(request, user)
        return redirect("/")

    return render(request, "registration/login.html", context)


def logout_v(request):
    if request.method == "POST":
        logout(request)

    return redirect("/")


def profile(request):
    context = {
        "votes_count": Voting.objects.filter(author=request.user.id).count(),
        "username": request.user.username
    }

    return render(request, "profile/profile.html", context)


class indexView(TemplateView):
    template_name = "index.html"


class votingView(TemplateView):
    def post(self, request, id):
        voting = get_object_or_404(Voting, pk=id)

        if "option" in request.POST:
            option = int(request.POST["option"]) - 1
            votes = json.loads(voting.votes)

            votes[option] += 1
            voting.votes = json.dumps(votes)

            voting.save()
            return redirect('/voting/')
        elif "comment" in request.POST:
            if not voting.comments_enabled:
                return HttpResponseBadRequest()
            comment = Comment(voting_id=voting, author=request.user, comment_text=request.POST["comment"])
            comment.save()
            return redirect('/voting/')

    def get(self, request, id):
        voting = get_object_or_404(Voting, pk=id)

        context = {
            'name': voting.name,
            'author': voting.author,
            'options': json.loads(voting.options)
        }

        return render(request, "vote.html", context)


class allVotingView(TemplateView):
    def get(self, request, *args, **kwargs):
        context = {
            "votings": Voting.objects.all()
        }

        return render(request, "voting.html", context)


class votingCommentView(TemplateView):
    def get(self, request, id, page):
        voting = get_object_or_404(Voting, pk=id)

        paginator = Paginator(voting.comment_set.all(), 15)
        unserialized = paginator.get_page(page)

        context = django.core.serializers.serialize("json", unserialized)

        return HttpResponse(context, content_type='application/json')


class createVotingView(TemplateView):
    template_name = "create_voting.html"

    def post(self, request):
        poll_name = request.POST["poll_title"]
        options = request.POST.getlist('options[]')
        votes = [0] * len(options)

        new_voting = Voting(name=poll_name, author=request.user, options=json.dumps(options), votes=json.dumps(votes))
        new_voting.save()

        return redirect('/voting/')

class votingResultsView(TemplateView):
    def get(self, request, id):
        voting = get_object_or_404(Voting, pk=id)
        variants = json.loads(voting.options)
        votes = json.loads(voting.votes)

        ratios = [x / sum(votes) for x in votes]

        context = {
            "opts": dict(zip(variants, votes)),
            "ratios": json.dumps(ratios),
            "total": sum(votes),
        }

        return render(request, "progress.html", context)