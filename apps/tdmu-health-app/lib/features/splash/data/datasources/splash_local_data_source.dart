import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';

class SplashLocalDataSource {
  SplashLocalDataSource();

  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<bool> hasAcceptedConsent() async {
    return await _prefs.getBool(StorageKeys.consentAccepted) ?? false;
  }

  Future<bool> hasStoredSession() async {
    final authSessionId = await _prefs.getString(StorageKeys.authSessionId);
    final anonymousSessionId = await _prefs.getString(StorageKeys.sessionId);
    return (authSessionId != null && authSessionId.trim().isNotEmpty) ||
        (anonymousSessionId != null && anonymousSessionId.trim().isNotEmpty);
  }
}
