import 'package:uuid/uuid.dart';

import '../../domain/entities/auth_device_session_entity.dart';
import '../../domain/entities/session_entity.dart';
import '../../domain/repositories/session_repository.dart';
import '../datasources/session_local_data_source.dart';
import '../datasources/session_remote_data_source.dart';

class SessionRepositoryImpl implements SessionRepository {
  SessionRepositoryImpl(this.local, this.remote);

  final SessionLocalDataSource local;
  final SessionRemoteDataSource remote;
  final Uuid _uuid = const Uuid();

  @override
  Future<void> clearSession() => local.clearSession();

  @override
  Future<SessionEntity> createAnonymousSession() => local.createAnonymousSession();

  @override
  Future<SessionEntity?> restoreSession() => local.restoreSession();

  @override
  Future<SessionEntity> login({required String email, required String password}) async {
    final loginResponse = await remote.login(email: email, password: password);
    final persisted = loginResponse.toPersistedModel(sessionId: _uuid.v4());
    await local.saveAuthenticatedSession(persisted);
    return persisted.toSessionEntity();
  }

  @override
  Future<void> register({
    required String email,
    required String password,
    required String fullName,
  }) {
    return remote.register(
      email: email,
      password: password,
      fullName: fullName,
    );
  }

  @override
  Future<void> forgotPassword({required String email}) {
    return remote.forgotPassword(email: email);
  }

  @override
  Future<void> resetPassword({required String token, required String newPassword}) {
    return remote.resetPassword(token: token, newPassword: newPassword);
  }

  @override
  Future<void> changePassword({required String currentPassword, required String newPassword}) {
    return remote.changePassword(
      currentPassword: currentPassword,
      newPassword: newPassword,
    );
  }

  @override
  Future<void> sendVerificationEmail({String? email}) {
    return remote.sendVerificationEmail(email: email);
  }

  @override
  Future<void> confirmVerification({required String token}) {
    return remote.confirmVerification(token: token);
  }

  @override
  Future<List<AuthDeviceSessionEntity>> listSessions() => remote.listSessions();

  @override
  Future<void> revokeSession(String sessionId) => remote.revokeSession(sessionId);

  @override
  Future<void> revokeAllSessions() => remote.revokeAllSessions();

  @override
  Future<void> refreshCurrentUser() async {
    final user = await remote.me();
    final session = await local.restoreSession();
    if (session == null || !session.isAuthenticated) {
      return;
    }

    final refreshed = session.copyWith(
      fullName: user.fullName,
      email: user.email,
      role: user.role,
      userId: user.id,
    );
    await local.saveSessionEntity(refreshed);
  }
}
