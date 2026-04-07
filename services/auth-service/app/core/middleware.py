from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware


async def request_context_middleware(request: Request, call_next):
    request.state.request_id = request.headers.get('X-Request-Id', str(uuid4()))
    started = perf_counter()
    response = await call_next(request)
    response.headers['X-Request-Id'] = request.state.request_id
    response.headers['X-Process-Time'] = f"{perf_counter() - started:.6f}"
    return response


def install_middleware(app: FastAPI) -> None:
    app.middleware('http')(request_context_middleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=['*'],
        allow_credentials=True,
        allow_methods=['*'],
        allow_headers=['*'],
    )
