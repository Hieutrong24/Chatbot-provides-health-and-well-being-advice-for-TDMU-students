import '../repositories/session_repository.dart';

class ChangePassword {
  const ChangePassword(this._repository);

  final SessionRepository _repository;

  Future<void> call({required String currentPassword, required String newPassword}) {
    return _repository.changePassword(currentPassword: currentPassword, newPassword: newPassword);
  }
}
