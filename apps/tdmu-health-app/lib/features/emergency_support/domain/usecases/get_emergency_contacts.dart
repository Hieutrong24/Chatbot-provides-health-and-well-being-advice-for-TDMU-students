import '../entities/emergency_contact_entity.dart';
import '../repositories/emergency_repository.dart';

class GetEmergencyContacts {
  const GetEmergencyContacts(this._repository);

  final EmergencyRepository _repository;

  List<EmergencyContactEntity> call() => _repository.getContacts();
}
