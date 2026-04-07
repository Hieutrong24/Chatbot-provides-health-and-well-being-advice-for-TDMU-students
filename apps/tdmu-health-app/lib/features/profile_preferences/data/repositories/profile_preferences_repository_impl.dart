import '../../domain/entities/profile_preferences_entity.dart';
import '../../domain/repositories/profile_preferences_repository.dart';
import '../datasources/profile_preferences_local_data_source.dart';
import '../models/profile_preferences_model.dart';

class ProfilePreferencesRepositoryImpl implements ProfilePreferencesRepository {
  ProfilePreferencesRepositoryImpl(this._localDataSource);

  final ProfilePreferencesLocalDataSource _localDataSource;

  @override
  Future<ProfilePreferencesEntity> load() => _localDataSource.load();

  @override
  Future<ProfilePreferencesEntity> save(ProfilePreferencesEntity value) {
    return _localDataSource.save(
      ProfilePreferencesModel(
        supportTone: value.supportTone,
        quickCheckinEnabled: value.quickCheckinEnabled,
        showEmergencyShortcuts: value.showEmergencyShortcuts,
      ),
    );
  }
}
