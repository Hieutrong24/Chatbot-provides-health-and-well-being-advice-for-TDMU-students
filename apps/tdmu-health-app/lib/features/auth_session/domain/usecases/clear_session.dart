import '../repositories/session_repository.dart';

class ClearSession {
  final SessionRepository repository;
  ClearSession(this.repository);
  Future<void> call() => repository.clearSession();
}
