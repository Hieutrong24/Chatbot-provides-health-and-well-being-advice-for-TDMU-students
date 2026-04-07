import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/profile_preferences_entity.dart';
import '../../domain/usecases/get_profile_preferences.dart';
import '../../domain/usecases/save_profile_preferences.dart';

final profilePreferencesControllerProvider = StateNotifierProvider<ProfilePreferencesController, AsyncValue<ProfilePreferencesEntity>>(
  (ref) => ProfilePreferencesController(
    loadUseCase: sl<GetProfilePreferences>(),
    saveUseCase: sl<SaveProfilePreferences>(),
  )..load(),
);

class ProfilePreferencesController extends StateNotifier<AsyncValue<ProfilePreferencesEntity>> {
  ProfilePreferencesController({
    required GetProfilePreferences loadUseCase,
    required SaveProfilePreferences saveUseCase,
  })  : _loadUseCase = loadUseCase,
        _saveUseCase = saveUseCase,
        super(const AsyncValue.loading());

  final GetProfilePreferences _loadUseCase;
  final SaveProfilePreferences _saveUseCase;

  Future<void> load() async {
    state = const AsyncValue.loading();
    state = await AsyncValue.guard(() => _loadUseCase());
  }

  Future<void> update({
    String? supportTone,
    bool? quickCheckinEnabled,
    bool? showEmergencyShortcuts,
  }) async {
    final current = state.value ?? await _loadUseCase();
    final next = current.copyWith(
      supportTone: supportTone,
      quickCheckinEnabled: quickCheckinEnabled,
      showEmergencyShortcuts: showEmergencyShortcuts,
    );
    state = AsyncValue.data(next);
    try {
      final saved = await _saveUseCase(next);
      state = AsyncValue.data(saved);
    } catch (error, stackTrace) {
      state = AsyncValue.error(error, stackTrace);
    }
  }
}
