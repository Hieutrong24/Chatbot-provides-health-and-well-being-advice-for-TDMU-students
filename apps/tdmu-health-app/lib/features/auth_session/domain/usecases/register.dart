import '../repositories/session_repository.dart';

class Register {
  Register(this.repository);

  final SessionRepository repository;

  Future<void> call({
    required String email,
    required String password,
    required String fullName,
  }) {
    return repository.register(
      email: email,
      password: password,
      fullName: fullName,
    );
  }
}
