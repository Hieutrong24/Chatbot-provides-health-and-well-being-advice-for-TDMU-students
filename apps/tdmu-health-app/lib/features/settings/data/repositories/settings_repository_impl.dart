import '../../domain/entities/app_settings_entity.dart';
import '../../domain/repositories/settings_repository.dart';
import '../datasources/settings_local_data_source.dart';

class SettingsRepositoryImpl implements SettingsRepository {
  SettingsRepositoryImpl(this._localDataSource);

  final SettingsLocalDataSource _localDataSource;

  @override
  Future<AppSettingsEntity> load() => _localDataSource.load();

  @override
  Future<AppSettingsEntity> updateLanguage(String languageCode) {
    return _localDataSource.saveLanguage(languageCode);
  }

  @override
  Future<AppSettingsEntity> updateThemeMode(bool isDarkMode) {
    return _localDataSource.saveThemeMode(isDarkMode);
  }
}
