import '../repositories/session_repository.dart';

class SendVerificationEmail {
  const SendVerificationEmail(this._repository);

  final SessionRepository _repository;

  Future<void> call({String? email}) {
    return _repository.sendVerificationEmail(email: email);
  }
}
