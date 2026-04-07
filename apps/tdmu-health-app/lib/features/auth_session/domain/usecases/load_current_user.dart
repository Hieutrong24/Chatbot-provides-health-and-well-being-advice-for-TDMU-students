import '../repositories/session_repository.dart';

class LoadCurrentUser {
  const LoadCurrentUser(this._repository);

  final SessionRepository _repository;

  Future<void> call() => _repository.refreshCurrentUser();
}
