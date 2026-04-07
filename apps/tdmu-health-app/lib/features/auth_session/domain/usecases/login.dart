import '../entities/session_entity.dart';
import '../repositories/session_repository.dart';

class Login {
  Login(this.repository);

  final SessionRepository repository;

  Future<SessionEntity> call({
    required String email,
    required String password,
  }) {
    return repository.login(email: email, password: password);
  }
}
