import 'auth_session_persisted_model.dart';
import 'auth_user_model.dart';

class AuthLoginResponseModel {
  const AuthLoginResponseModel({
    required this.accessToken,
    required this.tokenType,
    required this.expiresIn,
    required this.expiresAt,
    required this.user,
    this.refreshToken,
  });

  final String accessToken;
  final String tokenType;
  final int expiresIn;
  final DateTime expiresAt;
  final AuthUserModel user;
  final String? refreshToken;

  factory AuthLoginResponseModel.fromJson(Map<String, dynamic> json) {
    final rawExpiresAt = json['expires_at'] as String? ?? json['expiresAt'] as String?;
    final expiresIn = _toInt(json['expires_in'] ?? json['expiresIn']) ?? 3600;
    final expiresAt = DateTime.tryParse(rawExpiresAt ?? '') ??
        DateTime.now().toUtc().add(Duration(seconds: expiresIn));

    return AuthLoginResponseModel(
      accessToken: (json['access_token'] as String? ?? json['accessToken'] as String? ?? '').trim(),
      tokenType: (json['token_type'] as String? ?? json['tokenType'] as String? ?? 'bearer').trim(),
      expiresIn: expiresIn,
      expiresAt: expiresAt.toUtc(),
      user: AuthUserModel.fromJson(_asMap(json['user'])),
      refreshToken: (json['refresh_token'] as String? ?? json['refreshToken'] as String?)?.trim(),
    );
  }

  AuthSessionPersistedModel toPersistedModel({required String sessionId}) {
    return AuthSessionPersistedModel(
      sessionId: sessionId,
      user: user,
      accessToken: accessToken,
      tokenType: tokenType,
      expiresAt: expiresAt,
      refreshToken: refreshToken,
    );
  }

  static Map<String, dynamic> _asMap(Object? value) {
    if (value is Map<String, dynamic>) {
      return value;
    }
    if (value is Map) {
      return value.map((key, value) => MapEntry(key.toString(), value));
    }
    return <String, dynamic>{};
  }

  static int? _toInt(Object? value) {
    if (value is int) {
      return value;
    }
    if (value is String) {
      return int.tryParse(value);
    }
    return null;
  }
}
