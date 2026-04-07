import '../entities/app_settings_entity.dart';
import '../repositories/settings_repository.dart';

class GetAppSettings {
  const GetAppSettings(this._repository);

  final SettingsRepository _repository;

  Future<AppSettingsEntity> call() => _repository.load();
}
