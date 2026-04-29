from rest_framework.views import APIView
from rest_framework.response import Response
from django.core.cache import cache
from django.conf import settings

from .github_client import fetch_repo_data
from .llm_client import generate_summary

class RepoSummaryView(APIView):
    def get(self, request):
        owner = request.query_params.get("owner")
        repo = request.query_params.get("repo")

        if not owner or not repo:
            return Response({"error": "owner and repo are required"}, status=400)

        cache_key = f"summary:{owner}:{repo}"
        cached = cache.get(cache_key)
        if cached:
            return Response(cached)

        try:
            repo_data = fetch_repo_data(owner, repo)
            summary = generate_summary(repo_data)
        except Exception as e:
            return Response({"error": str(e)}, status=500)

        cache.set(cache_key, summary, timeout=settings.CACHE_TTL)
        return Response(summary)