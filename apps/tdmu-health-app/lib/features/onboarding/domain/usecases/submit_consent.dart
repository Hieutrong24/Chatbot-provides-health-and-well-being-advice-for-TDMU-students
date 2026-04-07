import '../entities/consent_entity.dart';
import '../repositories/onboarding_repository.dart';

class SubmitConsent {
  SubmitConsent(this.repository);
  final OnboardingRepository repository;

  Future<void> call(ConsentEntity consent) => repository.submitConsent(consent);
}
