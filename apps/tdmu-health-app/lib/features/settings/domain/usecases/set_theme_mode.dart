import '../entities/app_settings_entity.dart';
import '../repositories/settings_repository.dart';

class SetThemeMode {
  const SetThemeMode(this._repository);

  final SettingsRepository _repository;

  Future<AppSettingsEntity> call(bool isDarkMode) {
    return _repository.updateThemeMode(isDarkMode);
  }
}
