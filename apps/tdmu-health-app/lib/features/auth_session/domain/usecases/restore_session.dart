import '../entities/session_entity.dart';
import '../repositories/session_repository.dart';

class RestoreSession {
  final SessionRepository repository;

  RestoreSession(this.repository);

  Future<SessionEntity?> call() => repository.restoreSession();
}