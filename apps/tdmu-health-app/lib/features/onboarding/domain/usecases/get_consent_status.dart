import '../repositories/onboarding_repository.dart';

class GetConsentStatus {
  GetConsentStatus(this.repository);
  final OnboardingRepository repository;

  Future<bool> call() => repository.getConsentStatus();
}
