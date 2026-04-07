import 'package:flutter/material.dart';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../models/app_settings_model.dart';

class SettingsLocalDataSource {
  SettingsLocalDataSource();

  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<AppSettingsModel> load() async {
    final languageCode = await _prefs.getString(StorageKeys.languageCode);
    final themeMode = await _prefs.getString(StorageKeys.themeMode);
    return AppSettingsModel.fromStorage(
      languageCode: languageCode,
      themeMode: themeMode,
    );
  }

  Future<AppSettingsModel> saveLanguage(String languageCode) async {
    final normalized = languageCode == 'en' ? 'en' : 'vi';
    await _prefs.setString(StorageKeys.languageCode, normalized);
    final current = await load();
    return AppSettingsModel(
      locale: Locale(normalized),
      themeMode: current.themeMode,
    );
  }

  Future<AppSettingsModel> saveThemeMode(bool isDarkMode) async {
    await _prefs.setString(StorageKeys.themeMode, isDarkMode ? 'dark' : 'light');
    final current = await load();
    return AppSettingsModel(
      locale: current.locale,
      themeMode: isDarkMode ? ThemeMode.dark : ThemeMode.light,
    );
  }
}
