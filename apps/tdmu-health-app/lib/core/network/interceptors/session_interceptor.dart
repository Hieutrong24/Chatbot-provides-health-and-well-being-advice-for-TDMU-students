import 'package:dio/dio.dart';

import '../../constants/storage_keys.dart';
import '../../storage/shared_prefs_service.dart';

class SessionInterceptor extends Interceptor {
  SessionInterceptor(this.sharedPrefsService);

  final SharedPrefsService sharedPrefsService;

  static const String _headerName = 'X-Anonymous-Session-Id';

  @override
  Future<void> onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final sessionId = await sharedPrefsService.getString(StorageKeys.sessionId);
    if (sessionId != null && sessionId.isNotEmpty) {
      options.headers[_headerName] = sessionId;
    }
    handler.next(options);
  }

  @override
  Future<void> onResponse(Response response, ResponseInterceptorHandler handler) async {
    await _persistSessionId(response);
    handler.next(response);
  }

  @override
  Future<void> onError(DioException err, ErrorInterceptorHandler handler) async {
    if (err.response != null) {
      await _persistSessionId(err.response!);
    }
    handler.next(err);
  }

  Future<void> _persistSessionId(Response response) async {
    final headerSessionId =
        response.headers.value(_headerName) ??
            response.headers.value(_headerName.toLowerCase());

    if (headerSessionId != null && headerSessionId.isNotEmpty) {
      await sharedPrefsService.setString(StorageKeys.sessionId, headerSessionId);
      return;
    }

    final body = response.data;
    if (body is Map) {
      final data = body['data'];
      if (data is Map) {
        final sessionId = data['anon_session_id']?.toString();
        if (sessionId != null && sessionId.isNotEmpty) {
          await sharedPrefsService.setString(StorageKeys.sessionId, sessionId);
        }
      }
    }
  }
}