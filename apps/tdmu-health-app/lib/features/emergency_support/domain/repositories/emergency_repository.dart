import '../entities/emergency_contact_entity.dart';

abstract class EmergencyRepository {
  List<EmergencyContactEntity> getContacts();
}
