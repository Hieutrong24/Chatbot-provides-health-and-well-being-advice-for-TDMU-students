import '../entities/profile_preferences_entity.dart';

abstract class ProfilePreferencesRepository {
  Future<ProfilePreferencesEntity> load();
  Future<ProfilePreferencesEntity> save(ProfilePreferencesEntity value);
}
