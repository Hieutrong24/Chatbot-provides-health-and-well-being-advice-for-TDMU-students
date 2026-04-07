import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';

class OnboardingLocalDataSource {
  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<bool> getConsentStatus() async => await _prefs.getBool(StorageKeys.consentAccepted) ?? false;

  Future<void> saveConsentStatus(bool accepted) async {
    await _prefs.setBool(StorageKeys.consentAccepted, accepted);
  }
}
