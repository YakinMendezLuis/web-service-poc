from os import getenv

import uvicorn
from fastapi import FastAPI, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from app.v1.router import api_router


def create_app() -> FastAPI:
    app = FastAPI()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["Authorization", "Content-Type"],
        allow_credentials=True,
        max_age=600,
    )

    app.include_router(api_router, prefix="/v1")
    return app


app = create_app()


@app.api_route("/", methods=["GET", "OPTIONS"])
async def health_check(request: Request):
    if request.method == "OPTIONS":
        headers = {
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Methods": "*",
            "Access-Control-Allow-Headers": "Authorization, Content-Type",
            "Access-Control-Allow-Credentials": "true",
            "Access-Control-Max-Age": "600",
        }
        return Response(status_code=status.HTTP_204_NO_CONTENT, headers=headers)

    return f"{status.HTTP_200_OK}, OK"


if __name__ == "__main__":
    uvicorn.run(app, port=int(getenv("PORT", 8000)), host="0.0.0.0")
