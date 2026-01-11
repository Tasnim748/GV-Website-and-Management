from django.shortcuts import render
from django.views.generic import TemplateView


class LandingPageView(TemplateView):
    """
    Landing page for Greenvill Outdoors.
    Displays hero section and facility showcase.
    """
    template_name = 'website/landing.html'

