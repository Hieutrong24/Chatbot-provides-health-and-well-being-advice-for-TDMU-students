import '../repositories/session_repository.dart';

class RevokeOtherSessions {
  const RevokeOtherSessions(this._repository);

  final SessionRepository _repository;

  Future<void> call() => _repository.revokeAllSessions();
}
