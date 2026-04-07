class SessionEntity {
  const SessionEntity({
    required this.sessionId,
    required this.createdAt,
    this.isAuthenticated = false,
    this.userId,
    this.email,
    this.fullName,
    this.role,
    this.accessToken,
    this.tokenType,
    this.expiresAt,
  });

  final String sessionId;
  final DateTime createdAt;
  final bool isAuthenticated;
  final String? userId;
  final String? email;
  final String? fullName;
  final String? role;
  final String? accessToken;
  final String? tokenType;
  final DateTime? expiresAt;

  bool get isAnonymous => !isAuthenticated;

  SessionEntity copyWith({
    String? sessionId,
    DateTime? createdAt,
    bool? isAuthenticated,
    String? userId,
    String? email,
    String? fullName,
    String? role,
    String? accessToken,
    String? tokenType,
    DateTime? expiresAt,
  }) {
    return SessionEntity(
      sessionId: sessionId ?? this.sessionId,
      createdAt: createdAt ?? this.createdAt,
      isAuthenticated: isAuthenticated ?? this.isAuthenticated,
      userId: userId ?? this.userId,
      email: email ?? this.email,
      fullName: fullName ?? this.fullName,
      role: role ?? this.role,
      accessToken: accessToken ?? this.accessToken,
      tokenType: tokenType ?? this.tokenType,
      expiresAt: expiresAt ?? this.expiresAt,
    );
  }
}
