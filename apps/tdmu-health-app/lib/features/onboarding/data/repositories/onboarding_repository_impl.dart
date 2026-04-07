import '../../domain/entities/consent_entity.dart';
import '../../domain/repositories/onboarding_repository.dart';
import '../datasources/onboarding_local_data_source.dart';
import '../datasources/onboarding_remote_data_source.dart';
import '../models/consent_model.dart';

class OnboardingRepositoryImpl implements OnboardingRepository {
  final OnboardingLocalDataSource local;
  final OnboardingRemoteDataSource remote;
  OnboardingRepositoryImpl(this.local, this.remote);

  @override
  Future<bool> getConsentStatus() => local.getConsentStatus();

  @override
  Future<void> submitConsent(ConsentEntity consent) async {
    final model = ConsentModel(
      acceptedPrivacy: consent.acceptedPrivacy,
      acceptedSupportScope: consent.acceptedSupportScope,
      acceptedEmergencyNotice: consent.acceptedEmergencyNotice,
    );
    await remote.submitConsent(model);
    await local.saveConsentStatus(true);
  }
}
