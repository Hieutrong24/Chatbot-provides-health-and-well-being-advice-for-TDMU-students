import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/consent_entity.dart';
import '../../domain/repositories/onboarding_repository.dart';

final onboardingControllerProvider = Provider(
  (ref) => OnboardingController(sl<OnboardingRepository>()),
);

class OnboardingController {
  OnboardingController(this.repository);
  final OnboardingRepository repository;

  Future<bool> getConsentStatus() => repository.getConsentStatus();

  Future<void> submitConsent(ConsentEntity consent) => repository.submitConsent(consent);
}
