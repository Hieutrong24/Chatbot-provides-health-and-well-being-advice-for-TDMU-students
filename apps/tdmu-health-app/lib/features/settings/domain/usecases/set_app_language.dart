import '../entities/app_settings_entity.dart';
import '../repositories/settings_repository.dart';

class SetAppLanguage {
  const SetAppLanguage(this._repository);

  final SettingsRepository _repository;

  Future<AppSettingsEntity> call(String languageCode) {
    return _repository.updateLanguage(languageCode);
  }
}
