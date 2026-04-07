import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/app_settings_entity.dart';
import '../../domain/usecases/get_app_settings.dart';
import '../../domain/usecases/set_app_language.dart';
import '../../domain/usecases/set_theme_mode.dart';

class SettingsState {
  const SettingsState({
    required this.locale,
    required this.themeMode,
    this.isLoading = false,
  });

  final Locale locale;
  final ThemeMode themeMode;
  final bool isLoading;

  SettingsState copyWith({
    Locale? locale,
    ThemeMode? themeMode,
    bool? isLoading,
  }) {
    return SettingsState(
      locale: locale ?? this.locale,
      themeMode: themeMode ?? this.themeMode,
      isLoading: isLoading ?? this.isLoading,
    );
  }

  factory SettingsState.fromEntity(AppSettingsEntity entity) {
    return SettingsState(
      locale: entity.locale,
      themeMode: entity.themeMode,
    );
  }
}

final settingsControllerProvider = StateNotifierProvider<SettingsController, SettingsState>(
  (ref) => SettingsController(
    getSettingsUseCase: sl<GetAppSettings>(),
    setLanguageUseCase: sl<SetAppLanguage>(),
    setThemeModeUseCase: sl<SetThemeMode>(),
  )..load(),
);

class SettingsController extends StateNotifier<SettingsState> {
  SettingsController({
    required GetAppSettings getSettingsUseCase,
    required SetAppLanguage setLanguageUseCase,
    required SetThemeMode setThemeModeUseCase,
  })  : _getSettingsUseCase = getSettingsUseCase,
        _setLanguageUseCase = setLanguageUseCase,
        _setThemeModeUseCase = setThemeModeUseCase,
        super(const SettingsState(locale: Locale('vi'), themeMode: ThemeMode.light));

  final GetAppSettings _getSettingsUseCase;
  final SetAppLanguage _setLanguageUseCase;
  final SetThemeMode _setThemeModeUseCase;

  Future<void> load() async {
    final entity = await _getSettingsUseCase();
    state = SettingsState.fromEntity(entity);
  }

  Future<void> setLanguage(Locale locale) async {
    state = state.copyWith(locale: locale, isLoading: true);
    final entity = await _setLanguageUseCase(locale.languageCode);
    state = SettingsState.fromEntity(entity);
  }

  Future<void> setThemeMode(ThemeMode themeMode) async {
    state = state.copyWith(themeMode: themeMode, isLoading: true);
    final entity = await _setThemeModeUseCase(themeMode == ThemeMode.dark);
    state = SettingsState.fromEntity(entity);
  }
}
