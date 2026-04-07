import '../entities/profile_preferences_entity.dart';
import '../repositories/profile_preferences_repository.dart';

class GetProfilePreferences {
  const GetProfilePreferences(this._repository);

  final ProfilePreferencesRepository _repository;

  Future<ProfilePreferencesEntity> call() => _repository.load();
}
