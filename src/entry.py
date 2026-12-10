from workers import Response, WorkerEntrypoint


class Default(WorkerEntrypoint):
    async def fetch(self, request):
        """Handle API routes and delegate website requests to static assets."""
        url = request.url.split("?")[0]

        if url.endswith("/api/health"):
            return Response.json(
                {"status": "ok", "service": "gergotaksas", "runtime": "python"},
                headers={"Cache-Control": "no-store"},
            )

        if "/api/" in url:
            return Response.json(
                {"error": "Not found"},
                status=404,
                headers={"Cache-Control": "no-store"},
            )

        return await self.env.ASSETS.fetch(request)
