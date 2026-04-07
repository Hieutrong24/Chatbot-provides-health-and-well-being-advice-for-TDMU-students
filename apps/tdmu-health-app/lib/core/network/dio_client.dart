import 'package:dio/dio.dart';

import '../../app/config/app_config.dart';
import '../storage/secure_storage_service.dart';
import '../storage/shared_prefs_service.dart';
import 'interceptors/logging_interceptor.dart';
import 'interceptors/retry_interceptor.dart';
import 'interceptors/session_interceptor.dart';

class DioClient {
  DioClient._(this.dio);

  final Dio dio;

  factory DioClient({
    required AppConfig config,
    required SecureStorageService secureStorageService,
    required SharedPrefsService sharedPrefsService,
  }) {
    final dio = Dio(
      BaseOptions(
        baseUrl: config.apiBaseUrl,
        connectTimeout: const Duration(seconds: 20),
        receiveTimeout: const Duration(seconds: 20),
        sendTimeout: const Duration(seconds: 20),
        headers: const {
          'Accept': 'application/json',
          'Content-Type': 'application/json',
        },
      ),
    );

    dio.interceptors.add(
      InterceptorsWrapper(
        onRequest: (options, handler) async {
          final token =
              (await secureStorageService.read(key: 'token')) ??
                  (await secureStorageService.read(key: 'access_token'));

          if (token != null && token.isNotEmpty) {
            options.headers['Authorization'] = 'Bearer $token';
          }

          handler.next(options);
        },
      ),
    );

    dio.interceptors.add(SessionInterceptor(sharedPrefsService));
    dio.interceptors.add(LoggingInterceptor());
    dio.interceptors.add(RetryInterceptor(dio));

    return DioClient._(dio);
  }
}