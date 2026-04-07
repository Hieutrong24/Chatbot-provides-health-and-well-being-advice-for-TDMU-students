import '../entities/app_settings_entity.dart';

abstract class SettingsRepository {
  Future<AppSettingsEntity> load();
  Future<AppSettingsEntity> updateLanguage(String languageCode);
  Future<AppSettingsEntity> updateThemeMode(bool isDarkMode);
}
