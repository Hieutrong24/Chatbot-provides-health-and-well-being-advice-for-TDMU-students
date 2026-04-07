import '../entities/session_entity.dart';
import '../repositories/session_repository.dart';

class CreateAnonymousSession {
  final SessionRepository repository;
  CreateAnonymousSession(this.repository);
  Future<SessionEntity> call() => repository.createAnonymousSession();
}
