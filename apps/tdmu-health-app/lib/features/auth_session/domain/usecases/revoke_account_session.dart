import '../repositories/session_repository.dart';

class RevokeAccountSession {
  const RevokeAccountSession(this._repository);

  final SessionRepository _repository;

  Future<void> call(String sessionId) => _repository.revokeSession(sessionId);
}
