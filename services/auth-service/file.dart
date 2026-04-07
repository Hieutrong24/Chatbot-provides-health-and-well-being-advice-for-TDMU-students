syncpg.exceptions.InvalidPasswordError: password authentication failed for user "postgres"
INFO:     Shutting down
INFO:     Waiting for application shutdown.
INFO:     Application shutdown complete.
INFO:     Finished server process [21124]
INFO:     Stopping reloader process [22796]
(.venv) PS D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service> python -c "from app.core.config import settings; print(settings.database_url)"
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    from app.core.config import settings; print(settings.database_url)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ImportError: cannot import name 'settings' from 'app.core.config' (D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\core\config.py)
(.venv) PS D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service> python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8005
INFO:     Will watch for changes in these directories: ['D:\\WorkSpace\\UngDungDiDong\\tdmu-health-platform\\services\\auth-service']
INFO:     Uvicorn running on http://127.0.0.1:8005 (Press CTRL+C to quit)
INFO:     Started reloader process [23380] using WatchFiles 
INFO:     Started server process [25488]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     127.0.0.1:54429 - "POST /api/v1/auth/register HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
  + Exception Group Traceback (most recent call last):      
  |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_utils.py", line 76, in collapse_excgroups
  |     yield
  |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 177, in __call__
  |     async with anyio.create_task_group() as task_group: 
  |                ~~~~~~~~~~~~~~~~~~~~~~~^^
  |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\anyio\_backends\_asyncio.py", line 783, in __aexit__
  |     raise BaseExceptionGroup(
  |         "unhandled errors in a TaskGroup", self._exceptions
  |     ) from None
  | ExceptionGroup: unhandled errors in a TaskGroup (1 sub-exception)
  +-+---------------- 1 ----------------
    | Traceback (most recent call last):
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\uvicorn\protocols\http\httptools_impl.py", line 409, in run_asgi
    |     result = await app(  # type: ignore[func-returns-value]
    |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |         self.scope, self.receive, self.send
    |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\uvicorn\middleware\proxy_headers.py", line 60, in __call__     
    |     return await self.app(scope, receive, send)       
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^       
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\applications.py", line 1054, in __call__
    |     await super().__call__(scope, receive, send)      
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\applications.py", line 112, in __call__
    |     await self.middleware_stack(scope, receive, send) 
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\errors.py", line 187, in __call__
    |     raise exc
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\errors.py", line 165, in __call__
    |     await self.app(scope, receive, _send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\cors.py", line 85, in __call__
    |     await self.app(scope, receive, send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 176, in __call__
    |     with recv_stream, send_stream, collapse_excgroups():
    |                                    ~~~~~~~~~~~~~~~~~~^^
    |   File "C:\Users\trong\AppData\Local\Programs\Python\Python313\Lib\contextlib.py", line 162, in __exit__
    |     self.gen.throw(value)
    |     ~~~~~~~~~~~~~~^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_utils.py", line 82, in collapse_excgroups
    |     raise exc
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 178, in __call__
    |     response = await self.dispatch_func(request, call_next)
    |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\core\middleware.py", line 11, in request_context_middleware
    |     response = await call_next(request)
    |                ^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 156, in call_next
    |     raise app_exc
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 141, in coro
    |     await self.app(scope, receive_or_disconnect, send_no_error)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\exceptions.py", line 62, in __call__      
    |     await wrap_app_handling_exceptions(self.app, conn)(scope, receive, send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app      
    |     raise exc
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app      
    |     await app(scope, receive, sender)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 714, in __call__
    |     await self.middleware_stack(scope, receive, send) 
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 734, in app
    |     await route.handle(scope, receive, send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 288, in handle
    |     await self.app(scope, receive, send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 76, in app
    |     await wrap_app_handling_exceptions(app, request)(scope, receive, send)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app      
    |     raise exc
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app      
    |     await app(scope, receive, sender)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 73, in app
    |     response = await f(request)
    |                ^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\routing.py", line 301, in app
    |     raw_response = await run_endpoint_function(       
    |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^       
    |     ...<3 lines>...
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\routing.py", line 212, in run_endpoint_function        
    |     return await dependant.call(**values)
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\api\v1\endpoints\auth.py", line 17, in register
    |     return await service.register(payload, request=request)
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\services\auth_service.py", line 43, in register
    |     existing = await self.users.get_by_email(email_normalized)
    |                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\repositories\user_repository.py", line 13, in get_by_email
    |     result = await self.db.execute(stmt)
    |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\ext\asyncio\session.py", line 463, in execute       
    |     result = await greenlet_spawn(
    |              ^^^^^^^^^^^^^^^^^^^^^
    |     ...<6 lines>...
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 201, in greenlet_spawn
    |     result = context.throw(*sys.exc_info())
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2365, in execute
    |     return self._execute_internal(
    |            ~~~~~~~~~~~~~~~~~~~~~~^
    |         statement,
    |         ^^^^^^^^^^
    |     ...<4 lines>...
    |         _add_event=_add_event,
    |         ^^^^^^^^^^^^^^^^^^^^^^
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2241, in _execute_internal    
    |     conn = self._connection_for_bind(bind)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2110, in _connection_for_bind 
    |     return trans._connection_for_bind(engine, execution_options)
    |            ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "<string>", line 2, in _connection_for_bind    
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\state_changes.py", line 139, in _go
    |     ret_value = fn(self, *arg, **kw)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 1189, in _connection_for_bind 
    |     conn = bind.connect()
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 3274, in connect
    |     return self._connection_cls(self)
    |            ~~~~~~~~~~~~~~~~~~~~^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 146, in __init__
    |     self._dbapi_connection = engine.raw_connection()  
    |                              ~~~~~~~~~~~~~~~~~~~~~^^  
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 3298, in raw_connection       
    |     return self.pool.connect()
    |            ~~~~~~~~~~~~~~~~~^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 449, in connect
    |     return _ConnectionFairy._checkout(self)
    |            ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 1264, in _checkout
    |     fairy = _ConnectionRecord.checkout(pool)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 713, in checkout
    |     rec = pool._do_get()
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\impl.py", line 179, in _do_get
    |     with util.safe_reraise():
    |          ~~~~~~~~~~~~~~~~~^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py", line 146, in __exit__
    |     raise exc_value.with_traceback(exc_tb)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\impl.py", line 177, in _do_get
    |     return self._create_connection()
    |            ~~~~~~~~~~~~~~~~~~~~~~~^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 390, in _create_connection      
    |     return _ConnectionRecord(self)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 675, in __init__
    |     self.__connect()
    |     ~~~~~~~~~~~~~~^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 901, in __connect
    |     with util.safe_reraise():
    |          ~~~~~~~~~~~~~~~~~^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py", line 146, in __exit__
    |     raise exc_value.with_traceback(exc_tb)
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 897, in __connect
    |     self.dbapi_connection = connection = pool._invoke_creator(self)
    |                                          ~~~~~~~~~~~~~~~~~~~~^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\create.py", line 646, in connect
    |     return dialect.connect(*cargs, **cparams)
    |            ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\default.py", line 622, in connect
    |     return self.loaded_dbapi.connect(*cargs, **cparams)
    |            ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\dialects\postgresql\asyncpg.py", line 961, in connect
    |     await_only(creator_fn(*arg, **kw)),
    |     ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 132, in await_only 
    |     return current.parent.switch(awaitable)  # type: ignore[no-any-return,attr-defined] # noqa: E501
    |            ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 196, in greenlet_spawn
    |     value = await result
    |             ^^^^^^^^^^^^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connection.py", line 2443, in connect
    |     return await connect_utils._connect(
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |     ...<22 lines>...
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1218, in _connect
    |     conn = await _connect_addr(
    |            ^^^^^^^^^^^^^^^^^^^^
    |     ...<6 lines>...
    |     )
    |     ^
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1054, in _connect_addr
    |     return await __connect_addr(params, True, *args)  
    |            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^  
    |   File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1102, in __connect_addr        
    |     await connected
    | asyncpg.exceptions.InvalidPasswordError: password authentication failed for user "postgres"
    +------------------------------------

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\uvicorn\protocols\http\httptools_impl.py", line 409, in run_asgi     
    result = await app(  # type: ignore[func-returns-value] 
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 
        self.scope, self.receive, self.send
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\uvicorn\middleware\proxy_headers.py", line 60, in __call__
    return await self.app(scope, receive, send)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\applications.py", line 1054, in __call__
    await super().__call__(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\applications.py", line 112, in __call__
    await self.middleware_stack(scope, receive, send)       
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\errors.py", line 187, in __call__
    raise exc
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\errors.py", line 165, in __call__
    await self.app(scope, receive, _send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\cors.py", line 85, in __call__
    await self.app(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 176, in __call__
    with recv_stream, send_stream, collapse_excgroups():    
                                   ~~~~~~~~~~~~~~~~~~^^     
  File "C:\Users\trong\AppData\Local\Programs\Python\Python313\Lib\contextlib.py", line 162, in __exit__
    self.gen.throw(value)
    ~~~~~~~~~~~~~~^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_utils.py", line 82, in collapse_excgroups
    raise exc
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 178, in __call__
    response = await self.dispatch_func(request, call_next) 
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\core\middleware.py", line 11, in request_context_middleware
    response = await call_next(request)
               ^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 156, in call_next
    raise app_exc
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\base.py", line 141, in coro
    await self.app(scope, receive_or_disconnect, send_no_error)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\middleware\exceptions.py", line 62, in __call__
    await wrap_app_handling_exceptions(self.app, conn)(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 714, in __call__
    await self.middleware_stack(scope, receive, send)       
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 734, in app
    await route.handle(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 288, in handle
    await self.app(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 76, in app
    await wrap_app_handling_exceptions(app, request)(scope, receive, send)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\starlette\routing.py", line 73, in app
    response = await f(request)
               ^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\routing.py", line 301, in app
    raw_response = await run_endpoint_function(
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<3 lines>...
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\fastapi\routing.py", line 212, in run_endpoint_function
    return await dependant.call(**values)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\api\v1\endpoints\auth.py", line 17, in register
    return await service.register(payload, request=request) 
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ 
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\services\auth_service.py", line 43, in register
    existing = await self.users.get_by_email(email_normalized)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\auth-service\app\repositories\user_repository.py", line 13, in get_by_email
    result = await self.db.execute(stmt)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\ext\asyncio\session.py", line 463, in execute
    result = await greenlet_spawn(
             ^^^^^^^^^^^^^^^^^^^^^
    ...<6 lines>...
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 201, in greenlet_spawn   
    result = context.throw(*sys.exc_info())
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2365, in execute
    return self._execute_internal(
           ~~~~~~~~~~~~~~~~~~~~~~^
        statement,
        ^^^^^^^^^^
    ...<4 lines>...
        _add_event=_add_event,
        ^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2241, in _execute_internal
    conn = self._connection_for_bind(bind)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 2110, in _connection_for_bind       
    return trans._connection_for_bind(engine, execution_options)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 2, in _connection_for_bind
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\state_changes.py", line 139, in _go
    ret_value = fn(self, *arg, **kw)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\orm\session.py", line 1189, in _connection_for_bind       
    conn = bind.connect()
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 3274, in connect
    return self._connection_cls(self)
           ~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 146, in __init__
    self._dbapi_connection = engine.raw_connection()        
                             ~~~~~~~~~~~~~~~~~~~~~^^        
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\base.py", line 3298, in raw_connection
    return self.pool.connect()
           ~~~~~~~~~~~~~~~~~^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 449, in connect
    return _ConnectionFairy._checkout(self)
           ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 1264, in _checkout
    fairy = _ConnectionRecord.checkout(pool)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 713, in checkout
    rec = pool._do_get()
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\impl.py", line 179, in _do_get
    with util.safe_reraise():
         ~~~~~~~~~~~~~~~~~^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py", line 146, in __exit__
    raise exc_value.with_traceback(exc_tb)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\impl.py", line 177, in _do_get
    return self._create_connection()
           ~~~~~~~~~~~~~~~~~~~~~~~^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 390, in _create_connection
    return _ConnectionRecord(self)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 675, in __init__
    self.__connect()
    ~~~~~~~~~~~~~~^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 901, in __connect
    with util.safe_reraise():
         ~~~~~~~~~~~~~~~~~^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\langhelpers.py", line 146, in __exit__
    raise exc_value.with_traceback(exc_tb)
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\pool\base.py", line 897, in __connect
    self.dbapi_connection = connection = pool._invoke_creator(self)
                                         ~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\create.py", line 646, in connect
    return dialect.connect(*cargs, **cparams)
           ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\engine\default.py", line 622, in connect
    return self.loaded_dbapi.connect(*cargs, **cparams)     
           ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^     
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\dialects\postgresql\asyncpg.py", line 961, in connect     
    await_only(creator_fn(*arg, **kw)),
    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 132, in await_only       
    return current.parent.switch(awaitable)  # type: ignore[no-any-return,attr-defined] # noqa: E501
           ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\sqlalchemy\util\_concurrency_py3k.py", line 196, in greenlet_spawn   
    value = await result
            ^^^^^^^^^^^^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connection.py", line 2443, in connect
    return await connect_utils._connect(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<22 lines>...
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1218, in _connect
    conn = await _connect_addr(
           ^^^^^^^^^^^^^^^^^^^^
    ...<6 lines>...
    )
    ^
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1054, in _connect_addr
    return await __connect_addr(params, True, *args)        
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^        
  File "D:\WorkSpace\UngDungDiDong\tdmu-health-platform\services\knowledge-rag-service\.venv\Lib\site-packages\asyncpg\connect_utils.py", line 1102, in __connect_addr
    await connected
asyncpg.exceptions.InvalidPasswordError: password authentication failed for user "postgres"
