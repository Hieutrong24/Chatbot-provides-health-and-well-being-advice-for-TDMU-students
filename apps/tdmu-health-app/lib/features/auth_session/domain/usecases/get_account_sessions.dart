import '../entities/auth_device_session_entity.dart';
import '../repositories/session_repository.dart';

class GetAccountSessions {
  const GetAccountSessions(this._repository);

  final SessionRepository _repository;

  Future<List<AuthDeviceSessionEntity>> call() => _repository.listSessions();
}
