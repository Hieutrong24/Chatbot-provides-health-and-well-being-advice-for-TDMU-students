import '../entities/auth_device_session_entity.dart';
import '../entities/session_entity.dart';

abstract class SessionRepository {
  Future<SessionEntity> createAnonymousSession();
  Future<SessionEntity?> restoreSession();
  Future<void> clearSession();
  Future<SessionEntity> login({required String email, required String password});
  Future<void> register({
    required String email,
    required String password,
    required String fullName,
  });
  Future<void> forgotPassword({required String email});
  Future<void> resetPassword({required String token, required String newPassword});
  Future<void> changePassword({required String currentPassword, required String newPassword});
  Future<void> sendVerificationEmail({String? email});
  Future<void> confirmVerification({required String token});
  Future<List<AuthDeviceSessionEntity>> listSessions();
  Future<void> revokeSession(String sessionId);
  Future<void> revokeAllSessions();
  Future<void> refreshCurrentUser();
}
