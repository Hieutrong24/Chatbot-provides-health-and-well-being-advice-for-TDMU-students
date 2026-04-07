import '../../domain/entities/auth_device_session_entity.dart';

class AuthDeviceSessionModel extends AuthDeviceSessionEntity {
  const AuthDeviceSessionModel({
    required super.id,
    required super.issuedAt,
    required super.expiresAt,
    required super.isCurrent,
    super.deviceLabel,
    super.revokedAt,
  });

  factory AuthDeviceSessionModel.fromJson(Map<String, dynamic> json) {
    return AuthDeviceSessionModel(
      id: json['id']?.toString() ?? '',
      deviceLabel: json['device_label']?.toString() ?? json['deviceLabel']?.toString(),
      issuedAt: DateTime.tryParse(
            json['issued_at']?.toString() ?? json['issuedAt']?.toString() ?? '',
          )?.toUtc() ??
          DateTime.now().toUtc(),
      expiresAt: DateTime.tryParse(
            json['expires_at']?.toString() ?? json['expiresAt']?.toString() ?? '',
          )?.toUtc() ??
          DateTime.now().toUtc(),
      revokedAt: DateTime.tryParse(
        json['revoked_at']?.toString() ?? json['revokedAt']?.toString() ?? '',
      )?.toUtc(),
      isCurrent: json['is_current'] as bool? ?? json['isCurrent'] as bool? ?? false,
    );
  }
}
