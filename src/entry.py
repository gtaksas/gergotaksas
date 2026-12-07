from workers import Response, WorkerEntrypoint


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        """Python API routes; public HTML/CSS is served as Cloudflare static assets."""
        if request.url.endswith("/api/health"):
            return Response.json(
                {"status": "ok", "service": "gergotaksas", "runtime": "python"},
                headers={"Cache-Control": "no-store"},
            )
        return Response.json(
            {"error": "Not found"},
            status=404,
            headers={"Cache-Control": "no-store"},
        )
