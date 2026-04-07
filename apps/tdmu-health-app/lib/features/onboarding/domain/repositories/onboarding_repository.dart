import '../entities/consent_entity.dart';

abstract class OnboardingRepository {
  Future<bool> getConsentStatus();
  Future<void> submitConsent(ConsentEntity consent);
}
