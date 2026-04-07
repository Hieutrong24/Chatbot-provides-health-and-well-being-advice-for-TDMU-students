import '../entities/profile_preferences_entity.dart';
import '../repositories/profile_preferences_repository.dart';

class SaveProfilePreferences {
  const SaveProfilePreferences(this._repository);

  final ProfilePreferencesRepository _repository;

  Future<ProfilePreferencesEntity> call(ProfilePreferencesEntity value) {
    return _repository.save(value);
  }
}
