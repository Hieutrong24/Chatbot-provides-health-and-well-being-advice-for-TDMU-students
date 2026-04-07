class AuthDeviceSessionEntity {
  const AuthDeviceSessionEntity({
    required this.id,
    required this.issuedAt,
    required this.expiresAt,
    required this.isCurrent,
    this.deviceLabel,
    this.revokedAt,
  });

  final String id;
  final String? deviceLabel;
  final DateTime issuedAt;
  final DateTime expiresAt;
  final DateTime? revokedAt;
  final bool isCurrent;

  bool get isActive => revokedAt == null && expiresAt.isAfter(DateTime.now().toUtc());
}
