import 'dart:convert';

import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../models/profile_preferences_model.dart';

class ProfilePreferencesLocalDataSource {
  ProfilePreferencesLocalDataSource();

  static const _storageKey = 'profile_preferences';
  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<ProfilePreferencesModel> load() async {
    final raw = await _prefs.getString(_storageKey);
    if (raw == null || raw.trim().isEmpty) {
      return ProfilePreferencesModel.defaults();
    }

    final decoded = jsonDecode(raw);
    if (decoded is! Map<String, dynamic>) {
      return ProfilePreferencesModel.defaults();
    }
    return ProfilePreferencesModel.fromJson(decoded);
  }

  Future<ProfilePreferencesModel> save(ProfilePreferencesModel value) async {
    await _prefs.setString(_storageKey, jsonEncode(value.toJson()));
    return value;
  }
}
