import 'package:flutter/material.dart';

class AppSettingsEntity {
  const AppSettingsEntity({
    required this.locale,
    required this.themeMode,
  });

  final Locale locale;
  final ThemeMode themeMode;
}
