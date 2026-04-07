import '../repositories/session_repository.dart';

class ConfirmVerification {
  const ConfirmVerification(this._repository);

  final SessionRepository _repository;

  Future<void> call({required String token}) {
    return _repository.confirmVerification(token: token);
  }
}
