import 'package:flutter/material.dart';

import '../../domain/entities/app_settings_entity.dart';

class AppSettingsModel extends AppSettingsEntity {
  const AppSettingsModel({
    required super.locale,
    required super.themeMode,
  });

  factory AppSettingsModel.defaults() {
    return const AppSettingsModel(
      locale: Locale('vi'),
      themeMode: ThemeMode.light,
    );
  }

  factory AppSettingsModel.fromStorage({
    String? languageCode,
    String? themeMode,
  }) {
    final normalizedLanguage = languageCode == 'en' ? 'en' : 'vi';
    final normalizedTheme = themeMode == 'dark' ? ThemeMode.dark : ThemeMode.light;
    return AppSettingsModel(
      locale: Locale(normalizedLanguage),
      themeMode: normalizedTheme,
    );
  }
}
