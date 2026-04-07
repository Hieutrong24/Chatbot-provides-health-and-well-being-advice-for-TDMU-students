import '../../domain/entities/session_entity.dart';
import 'auth_user_model.dart';

class AuthSessionPersistedModel {
  const AuthSessionPersistedModel({
    required this.sessionId,
    required this.user,
    required this.accessToken,
    required this.tokenType,
    required this.expiresAt,
    this.refreshToken,
  });

  final String sessionId;
  final AuthUserModel user;
  final String accessToken;
  final String tokenType;
  final DateTime expiresAt;
  final String? refreshToken;

  factory AuthSessionPersistedModel.fromJson(Map<String, dynamic> json) {
    return AuthSessionPersistedModel(
      sessionId: json['session_id'] as String? ?? json['sessionId'] as String? ?? '',
      user: AuthUserModel.fromJson(_asMap(json['user'])),
      accessToken: json['access_token'] as String? ?? json['accessToken'] as String? ?? '',
      tokenType: json['token_type'] as String? ?? json['tokenType'] as String? ?? 'bearer',
      expiresAt: DateTime.tryParse(
        json['expires_at'] as String? ?? json['expiresAt'] as String? ?? '',
      ) ??
          DateTime.now().toUtc(),
      refreshToken: json['refresh_token'] as String? ?? json['refreshToken'] as String?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'session_id': sessionId,
      'user': user.toJson(),
      'access_token': accessToken,
      'token_type': tokenType,
      'expires_at': expiresAt.toUtc().toIso8601String(),
      if (refreshToken != null && refreshToken!.isNotEmpty) 'refresh_token': refreshToken,
    };
  }

  SessionEntity toSessionEntity() {
    return user.toSession(
      sessionId: sessionId,
      accessToken: accessToken,
      tokenType: tokenType,
      expiresAt: expiresAt,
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
}
