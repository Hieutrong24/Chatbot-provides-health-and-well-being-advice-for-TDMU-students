import '../../domain/entities/session_entity.dart';

class AuthUserModel {
  const AuthUserModel({
    required this.id,
    required this.email,
    required this.fullName,
    required this.role,
    required this.isActive,
    required this.createdAt,
    this.isEmailVerified,
  });

  final String id;
  final String email;
  final String fullName;
  final String role;
  final bool isActive;
  final DateTime createdAt;
  final bool? isEmailVerified;

  factory AuthUserModel.fromJson(Map<String, dynamic> json) {
    return AuthUserModel(
      id: json['id'].toString(),
      email: (json['email'] as String? ?? '').trim().toLowerCase(),
      fullName: (json['full_name'] as String? ?? json['fullName'] as String? ?? '').trim(),
      role: (json['role'] as String? ?? 'user').trim(),
      isActive: json['is_active'] as bool? ?? json['isActive'] as bool? ?? true,
      createdAt: DateTime.tryParse(
        json['created_at'] as String? ?? json['createdAt'] as String? ?? '',
      ) ??
          DateTime.now(),
      isEmailVerified: json['is_email_verified'] as bool? ?? json['isEmailVerified'] as bool?,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'email': email,
      'full_name': fullName,
      'role': role,
      'is_active': isActive,
      'created_at': createdAt.toUtc().toIso8601String(),
      if (isEmailVerified != null) 'is_email_verified': isEmailVerified,
    };
  }

  SessionEntity toSession({
    required String sessionId,
    required String accessToken,
    required String tokenType,
    required DateTime expiresAt,
  }) {
    return SessionEntity(
      sessionId: sessionId,
      createdAt: createdAt,
      isAuthenticated: true,
      userId: id,
      email: email,
      fullName: fullName,
      role: role,
      accessToken: accessToken,
      tokenType: tokenType,
      expiresAt: expiresAt,
    );
  }
}
