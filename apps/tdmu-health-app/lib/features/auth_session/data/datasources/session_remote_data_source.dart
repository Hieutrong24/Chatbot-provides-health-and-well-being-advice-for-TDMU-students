import 'package:dio/dio.dart';

import '../../../../core/network/dio_client.dart';
import '../models/auth_device_session_model.dart';
import '../models/auth_login_response_model.dart';
import '../models/auth_user_model.dart';

class SessionRemoteDataSource {
  SessionRemoteDataSource({required DioClient dioClient}) : _dio = dioClient.dio;

  final Dio _dio;

  Future<void> register({
    required String email,
    required String password,
    required String fullName,
    bool sendVerificationEmail = false,
  }) async {
    try {
      final response = await _dio.post(
        '/auth/register',
        data: {
          'email': email.trim().toLowerCase(),
          'password': password,
          'full_name': fullName.trim(),
          'role': 'user',
          'send_verification_email': sendVerificationEmail,
        },
      );

      final body = _asMap(response.data);
      final success = body['success'] == true;
      final data = _asMap(body['data']);

      if (!success || data.isEmpty) {
        throw Exception('Không thể tạo tài khoản trên API Gateway.');
      }

      AuthUserModel.fromJson(data);
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể tạo tài khoản trên API Gateway.',
        ),
      );
    }
  }

  Future<AuthLoginResponseModel> login({
    required String email,
    required String password,
  }) async {
    try {
      final response = await _dio.post(
        '/auth/login',
        data: {
          'email': email.trim().toLowerCase(),
          'password': password,
        },
      );

      final body = _asMap(response.data);
      final success = body['success'] == true;
      final data = _asMap(body['data']);

      if (!success || data.isEmpty) {
        throw Exception('Đăng nhập không thành công.');
      }

      return AuthLoginResponseModel.fromJson(data);
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể đăng nhập vào API Gateway.',
        ),
      );
    }
  }

  Future<AuthUserModel> me() async {
    try {
      final response = await _dio.get('/auth/me');
      final body = _asMap(response.data);
      final success = body['success'] == true;
      final data = _asMap(body['data']);

      if (!success || data.isEmpty) {
        throw Exception('Không thể lấy thông tin tài khoản hiện tại.');
      }

      return AuthUserModel.fromJson(data);
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể lấy thông tin tài khoản hiện tại.',
        ),
      );
    }
  }

  Future<void> forgotPassword({required String email}) async {
    try {
      final response = await _dio.post(
        '/auth/password/forgot',
        data: {
          'email': email.trim().toLowerCase(),
        },
      );

      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể gửi yêu cầu đặt lại mật khẩu.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể gửi yêu cầu đặt lại mật khẩu.',
        ),
      );
    }
  }

  Future<void> resetPassword({
    required String token,
    required String newPassword,
  }) async {
    try {
      final response = await _dio.post(
        '/auth/password/reset',
        data: {
          'token': token.trim(),
          'new_password': newPassword,
        },
      );

      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể đặt lại mật khẩu.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể đặt lại mật khẩu.',
        ),
      );
    }
  }

  Future<void> changePassword({
    required String currentPassword,
    required String newPassword,
  }) async {
    try {
      final response = await _dio.post(
        '/auth/password/change',
        data: {
          'current_password': currentPassword,
          'new_password': newPassword,
        },
      );

      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể cập nhật mật khẩu.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể cập nhật mật khẩu.',
        ),
      );
    }
  }

  Future<void> sendVerificationEmail({String? email}) async {
    try {
      final response = await _dio.post(
        '/auth/verify-email/send',
        data: {
          if (email != null && email.trim().isNotEmpty) 'email': email.trim().toLowerCase(),
        },
      );

      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể gửi email xác minh.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể gửi email xác minh.',
        ),
      );
    }
  }

  Future<void> confirmVerification({required String token}) async {
    try {
      final response = await _dio.post(
        '/auth/verify-email/confirm',
        data: {
          'token': token.trim(),
        },
      );

      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể xác minh email.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể xác minh email.',
        ),
      );
    }
  }

  Future<List<AuthDeviceSessionModel>> listSessions() async {
    try {
      final response = await _dio.get('/auth/sessions');
      final body = _asMap(response.data);
      final success = body['success'] == true;
      final data = _asMap(body['data']);
      final items = data['items'];

      if (!success || items is! List) {
        throw Exception('Không thể lấy danh sách phiên đăng nhập.');
      }

      return items
          .map((item) => AuthDeviceSessionModel.fromJson(_asMap(item)))
          .toList(growable: false);
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể lấy danh sách phiên đăng nhập.',
        ),
      );
    }
  }

  Future<void> revokeSession(String sessionId) async {
    try {
      final response = await _dio.delete('/auth/sessions/$sessionId');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể thu hồi phiên đăng nhập.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể thu hồi phiên đăng nhập.',
        ),
      );
    }
  }

  Future<void> revokeAllSessions() async {
    try {
      final response = await _dio.delete('/auth/sessions/revoke-all');
      final body = _asMap(response.data);
      if (body['success'] != true) {
        throw Exception('Không thể thu hồi tất cả phiên đăng nhập.');
      }
    } on DioException catch (error) {
      throw Exception(
        _readableErrorMessage(
          error,
          fallback: 'Không thể thu hồi tất cả phiên đăng nhập.',
        ),
      );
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
      if (message != null && message.trim().isNotEmpty) {
        return message.trim();
      }
    }

    if (error.type == DioExceptionType.connectionError ||
        error.type == DioExceptionType.connectionTimeout ||
        error.type == DioExceptionType.receiveTimeout ||
        error.type == DioExceptionType.sendTimeout) {
      return 'Không kết nối được API Gateway. Hãy kiểm tra backend và API_BASE_URL.';
    }

    if (error.response?.statusCode == 401) {
      return 'Phiên đăng nhập không hợp lệ hoặc đã hết hạn. Hãy đăng nhập lại.';
    }

    return fallback;
  }
}
