import 'package:dio/dio.dart';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/network/dio_client.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../models/consent_model.dart';

class OnboardingRemoteDataSource {
  OnboardingRemoteDataSource({
    required DioClient dioClient,
    required SharedPrefsService sharedPrefsService,
  })  : _dio = dioClient.dio,
        _sharedPrefsService = sharedPrefsService;

  final Dio _dio;
  final SharedPrefsService _sharedPrefsService;

  static const String _policyVersion = '2025.12';

  Future<void> submitConsent(ConsentModel model) async {
    if (!model.isValid) {
      throw Exception('Bạn cần đồng ý đầy đủ các điều khoản trước khi tiếp tục.');
    }

    try {
      await _ensureAnonymousSession();

      final response = await _dio.post(
        '/auth/consent',
        data: const {
          'accepted': true,
          'policy_version': _policyVersion,
        },
      );

      final body = _asMap(response.data);
      final success = body['success'] == true;
      final data = _asMap(body['data']);

      if (!success || data['accepted'] != true) {
        throw Exception('Không thể ghi nhận chấp thuận từ API Gateway.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể gửi biểu mẫu chấp thuận đến API Gateway.',
        ),
      );
    }
  }

  Future<void> _ensureAnonymousSession() async {
    final existingSessionId = await _sharedPrefsService.getString(StorageKeys.sessionId);
    if (existingSessionId != null && existingSessionId.isNotEmpty) {
      return;
    }

    final response = await _dio.post('/auth/anonymous-session');
    final body = _asMap(response.data);
    final data = _asMap(body['data']);
    final sessionId = data['anon_session_id']?.toString();

    if (sessionId != null && sessionId.isNotEmpty) {
      await _sharedPrefsService.setString(StorageKeys.sessionId, sessionId);
    }
  }

  Map<String, dynamic> _asMap(Object? value) {
    if (value is Map<String, dynamic>) {
      return value;
    }
    if (value is Map) {
      return value.map((key, value) => MapEntry(key.toString(), value));
    }
    return <String, dynamic>{};
  }

  String _readableErrorMessage(DioException error, {required String fallback}) {
    final data = error.response?.data;
    if (data is Map) {
      final message = data['message']?.toString();
      if (message != null && message.isNotEmpty) {
        return message;
      }
    }

    if (error.type == DioExceptionType.connectionError ||
        error.type == DioExceptionType.connectionTimeout ||
        error.type == DioExceptionType.receiveTimeout ||
        error.type == DioExceptionType.sendTimeout) {
      return 'Không kết nối được API Gateway. Hãy kiểm tra backend và API_BASE_URL.';
    }

    return fallback;
  }
}