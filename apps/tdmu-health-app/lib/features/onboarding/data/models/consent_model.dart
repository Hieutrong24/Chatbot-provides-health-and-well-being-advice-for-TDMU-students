import '../../domain/entities/consent_entity.dart';

class ConsentModel extends ConsentEntity {
  const ConsentModel({
    required super.acceptedPrivacy,
    required super.acceptedSupportScope,
    required super.acceptedEmergencyNotice,
  });
}
