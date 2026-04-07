import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/emergency_contact_entity.dart';
import '../../domain/usecases/get_emergency_contacts.dart';

final emergencyControllerProvider = Provider(
  (ref) => EmergencyController(sl<GetEmergencyContacts>()),
);

class EmergencyController {
  EmergencyController(this._getEmergencyContacts);

  final GetEmergencyContacts _getEmergencyContacts;

  List<EmergencyContactEntity> contacts() => _getEmergencyContacts();
}
