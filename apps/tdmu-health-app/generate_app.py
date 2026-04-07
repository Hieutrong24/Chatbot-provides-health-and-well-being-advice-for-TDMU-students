from pathlib import Path
import textwrap, json

root = Path('/mnt/data/tdmu-health-app')

files = {}

def add(path, content):
    files[path] = textwrap.dedent(content).lstrip('\n')

# Root files
add('README.md', '''
# TDMU Health App

Flutter mobile/web application for student wellbeing support.

## Tech stack
- Flutter stable
- Dart 3+
- Riverpod
- Dio
- get_it
- go_router
- SharedPreferences + FlutterSecureStorage

## Run
```bash
flutter pub get
flutter run
```

## Test
```bash
flutter test
```

## Environment
Copy `.env.example` to `.env` if needed.
''')

add('.env.example', '''
API_BASE_URL=https://mock.tdmu.local/api
APP_NAME=TDMU Health App
APP_ENV=development
''')

add('analysis_options.yaml', '''
include: package:flutter_lints/flutter.yaml

linter:
  rules:
    prefer_single_quotes: true
    avoid_print: true
''')

add('pubspec.yaml', '''
name: tdmu_health_app
description: TDMU Health App
publish_to: 'none'
version: 1.0.0+1

environment:
  sdk: '>=3.3.0 <4.0.0'

dependencies:
  flutter:
    sdk: flutter
  flutter_localizations:
    sdk: flutter
  cupertino_icons: ^1.0.8
  flutter_riverpod: ^2.5.1
  get_it: ^7.7.0
  go_router: ^14.2.0
  dio: ^5.7.0
  shared_preferences: ^2.3.2
  flutter_secure_storage: ^9.2.2
  flutter_dotenv: ^5.1.0
  intl: ^0.20.2
  fl_chart: ^0.69.0
  uuid: ^4.5.1

dev_dependencies:
  flutter_test:
    sdk: flutter
  flutter_lints: ^5.0.0

flutter:
  uses-material-design: true
  assets:
    - .env.example
    - assets/images/
    - assets/icons/
    - assets/animations/
    - assets/l10n/
''')

# Placeholder files/assets
for d in ['android','ios','web','linux','macos','windows','build','assets/icons','assets/images','assets/animations','assets/fonts','assets/l10n','test/unit','test/widget','integration_test']:
    add(f'{d}/.gitkeep', '')

add('assets/l10n/en.json', '{"app_name":"TDMU Health App"}\n')
add('assets/l10n/vi.json', '{"app_name":"Ứng dụng Sức khỏe TDMU"}\n')
add('assets/images/placeholder.txt', 'placeholder asset\n')
add('assets/icons/placeholder.txt', 'placeholder asset\n')
add('assets/animations/placeholder.txt', 'placeholder asset\n')

# Core app
add('lib/main.dart', '''
import 'bootstrap.dart';

void main() {
  bootstrap();
}
''')

add('lib/bootstrap.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_dotenv/flutter_dotenv.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'app/app.dart';
import 'core/di/injector.dart';

Future<void> bootstrap() async {
  WidgetsFlutterBinding.ensureInitialized();
  await dotenv.load(fileName: '.env.example');
  await configureDependencies();
  runApp(const ProviderScope(child: TDMUHealthApp()));
}
''')

add('lib/app/app.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'localization/app_localizations.dart';
import 'router/app_router.dart';
import 'theme/app_theme.dart';
import '../features/settings/presentation/controllers/settings_controller.dart';

class TDMUHealthApp extends ConsumerWidget {
  const TDMUHealthApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final settings = ref.watch(settingsControllerProvider);
    final router = ref.watch(appRouterProvider);
    return MaterialApp.router(
      title: 'TDMU Health App',
      debugShowCheckedModeBanner: false,
      theme: AppTheme.light,
      darkTheme: AppTheme.dark,
      themeMode: settings.themeMode,
      locale: settings.locale,
      supportedLocales: AppLocalizations.supportedLocales,
      localizationsDelegates: AppLocalizations.localizationsDelegates,
      routerConfig: router,
    );
  }
}
''')

add('lib/app/router/route_names.dart', '''
class RouteNames {
  static const splash = '/';
  static const welcome = '/welcome';
  static const privacy = '/privacy';
  static const consent = '/consent';
  static const home = '/home';
  static const chat = '/chat';
  static const mood = '/mood';
  static const moodHistory = '/mood/history';
  static const wellbeing = '/wellbeing';
  static const wellbeingResult = '/wellbeing/result';
  static const resources = '/resources';
  static const resourceDetail = '/resources/detail';
  static const emergency = '/emergency';
  static const settings = '/settings';
}
''')

add('lib/app/router/route_guards.dart', '''
import '../../core/di/injector.dart';
import '../../features/auth_session/domain/usecases/restore_session.dart';
import '../../features/onboarding/domain/usecases/get_consent_status.dart';
import 'route_names.dart';

Future<String?> onboardingGuard() async {
  final consented = await sl<GetConsentStatus>().call();
  if (!consented) return RouteNames.welcome;
  return null;
}

Future<String?> splashRedirect() async {
  final consented = await sl<GetConsentStatus>().call();
  if (!consented) return RouteNames.welcome;
  final session = await sl<RestoreSession>().call();
  if (session == null) return RouteNames.welcome;
  return RouteNames.home;
}
''')

add('lib/app/router/app_router.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../features/chat/presentation/pages/chat_page.dart';
import '../../features/emergency_support/presentation/pages/emergency_support_page.dart';
import '../../features/home/presentation/pages/home_page.dart';
import '../../features/mood_tracker/presentation/pages/mood_checkin_page.dart';
import '../../features/mood_tracker/presentation/pages/mood_history_page.dart';
import '../../features/onboarding/presentation/pages/consent_page.dart';
import '../../features/onboarding/presentation/pages/privacy_notice_page.dart';
import '../../features/onboarding/presentation/pages/welcome_page.dart';
import '../../features/resources/presentation/pages/resource_detail_page.dart';
import '../../features/resources/presentation/pages/resource_list_page.dart';
import '../../features/settings/presentation/pages/settings_page.dart';
import '../../features/splash/presentation/pages/splash_page.dart';
import '../../features/wellbeing/presentation/pages/wellbeing_assessment_page.dart';
import '../../features/wellbeing/presentation/pages/wellbeing_result_page.dart';
import 'route_names.dart';

final appRouterProvider = Provider<GoRouter>((ref) {
  return GoRouter(
    initialLocation: RouteNames.splash,
    routes: [
      GoRoute(path: RouteNames.splash, builder: (_, __) => const SplashPage()),
      GoRoute(path: RouteNames.welcome, builder: (_, __) => const WelcomePage()),
      GoRoute(path: RouteNames.privacy, builder: (_, __) => const PrivacyNoticePage()),
      GoRoute(path: RouteNames.consent, builder: (_, __) => const ConsentPage()),
      GoRoute(path: RouteNames.home, builder: (_, __) => const HomePage()),
      GoRoute(path: RouteNames.chat, builder: (_, __) => const ChatPage()),
      GoRoute(path: RouteNames.mood, builder: (_, __) => const MoodCheckinPage()),
      GoRoute(path: RouteNames.moodHistory, builder: (_, __) => const MoodHistoryPage()),
      GoRoute(path: RouteNames.wellbeing, builder: (_, __) => const WellbeingAssessmentPage()),
      GoRoute(path: RouteNames.wellbeingResult, builder: (_, state) {
        final score = (state.extra as int?) ?? 0;
        return WellbeingResultPage(score: score);
      }),
      GoRoute(path: RouteNames.resources, builder: (_, __) => const ResourceListPage(), routes: [
        GoRoute(path: 'detail', builder: (_, state) => ResourceDetailPage(resourceId: state.uri.queryParameters['id'] ?? '1')),
      ]),
      GoRoute(path: RouteNames.emergency, builder: (_, __) => const EmergencySupportPage()),
      GoRoute(path: RouteNames.settings, builder: (_, __) => const SettingsPage()),
    ],
  );
});
''')

add('lib/app/theme/app_colors.dart', '''
import 'package:flutter/material.dart';

class AppColors {
  static const primary = Color(0xFF006C67);
  static const secondary = Color(0xFF5D5FEF);
  static const danger = Color(0xFFD92D20);
  static const warning = Color(0xFFF79009);
  static const success = Color(0xFF12B76A);
}
''')
add('lib/app/theme/app_spacing.dart', '''
class AppSpacing {
  static const xs = 4.0;
  static const sm = 8.0;
  static const md = 16.0;
  static const lg = 24.0;
  static const xl = 32.0;
}
''')
add('lib/app/theme/app_text_styles.dart', '''
import 'package:flutter/material.dart';

class AppTextStyles {
  static const headline = TextStyle(fontSize: 24, fontWeight: FontWeight.bold);
  static const title = TextStyle(fontSize: 18, fontWeight: FontWeight.w600);
  static const body = TextStyle(fontSize: 14, fontWeight: FontWeight.w400);
}
''')
add('lib/app/theme/app_theme.dart', '''
import 'package:flutter/material.dart';

import 'app_colors.dart';

class AppTheme {
  static final light = ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: AppColors.primary, brightness: Brightness.light),
    useMaterial3: true,
  );

  static final dark = ThemeData(
    colorScheme: ColorScheme.fromSeed(seedColor: AppColors.primary, brightness: Brightness.dark),
    useMaterial3: true,
  );
}
''')

add('lib/app/config/env.dart', '''
import 'package:flutter_dotenv/flutter_dotenv.dart';

class Env {
  static String get apiBaseUrl => dotenv.env['API_BASE_URL'] ?? 'https://mock.tdmu.local/api';
  static String get appName => dotenv.env['APP_NAME'] ?? 'TDMU Health App';
  static String get appEnv => dotenv.env['APP_ENV'] ?? 'development';
}
''')
add('lib/app/config/flavor.dart', '''
enum Flavor { development, production }
''')
add('lib/app/config/app_config.dart', '''
import 'env.dart';
import 'flavor.dart';

class AppConfig {
  final String appName;
  final String apiBaseUrl;
  final Flavor flavor;

  const AppConfig({required this.appName, required this.apiBaseUrl, required this.flavor});

  factory AppConfig.fromEnv() {
    return AppConfig(
      appName: Env.appName,
      apiBaseUrl: Env.apiBaseUrl,
      flavor: Env.appEnv == 'production' ? Flavor.production : Flavor.development,
    );
  }
}
''')

add('lib/app/localization/app_localizations.dart', '''
import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_localizations/flutter_localizations.dart';

class AppLocalizations {
  final Locale locale;
  const AppLocalizations(this.locale);

  static const supportedLocales = [Locale('en'), Locale('vi')];
  static const localizationsDelegates = [
    _AppLocalizationsDelegate(),
    GlobalMaterialLocalizations.delegate,
    GlobalWidgetsLocalizations.delegate,
    GlobalCupertinoLocalizations.delegate,
  ];

  static AppLocalizations of(BuildContext context) => Localizations.of<AppLocalizations>(context, AppLocalizations)!;

  static const _localized = {
    'en': {
      'home': 'Home',
      'chat': 'Chat',
      'settings': 'Settings',
      'consent': 'Consent',
      'continue': 'Continue',
    },
    'vi': {
      'home': 'Trang chủ',
      'chat': 'Trò chuyện',
      'settings': 'Cài đặt',
      'consent': 'Đồng thuận',
      'continue': 'Tiếp tục',
    }
  };

  String t(String key) => _localized[locale.languageCode]?[key] ?? _localized['en']![key] ?? key;
}

class _AppLocalizationsDelegate extends LocalizationsDelegate<AppLocalizations> {
  const _AppLocalizationsDelegate();

  @override
  bool isSupported(Locale locale) => ['en', 'vi'].contains(locale.languageCode);

  @override
  Future<AppLocalizations> load(Locale locale) => SynchronousFuture(AppLocalizations(locale));

  @override
  bool shouldReload(covariant LocalizationsDelegate<AppLocalizations> old) => false;
}
''')
add('lib/app/localization/generated/.gitkeep', '')

# Core constants and utilities
add('lib/core/constants/api_constants.dart', "class ApiConstants { static const timeoutSeconds = 15; }\n")
add('lib/core/constants/app_constants.dart', "class AppConstants { static const appTitle = 'TDMU Health App'; }\n")
add('lib/core/constants/storage_keys.dart', '''
class StorageKeys {
  static const consentAccepted = 'consentAccepted';
  static const sessionId = 'sessionId';
  static const language = 'language';
  static const themeMode = 'themeMode';
  static const moodEntries = 'moodEntries';
}
''')
add('lib/core/constants/risk_constants.dart', '''
class RiskConstants {
  static const riskyKeywords = ['tự tử', 'muốn chết', 'end my life', 'hurt myself'];
}
''')
add('lib/core/error/failures.dart', '''
class Failure {
  final String message;
  const Failure(this.message);
}

class NetworkFailure extends Failure { const NetworkFailure(super.message); }
class CacheFailure extends Failure { const CacheFailure(super.message); }
''')
add('lib/core/error/exceptions.dart', '''
class AppException implements Exception {
  final String message;
  AppException(this.message);
  @override
  String toString() => message;
}
''')
add('lib/core/error/error_mapper.dart', '''
import 'exceptions.dart';
import 'failures.dart';

Failure mapError(Object error) {
  if (error is AppException) return Failure(error.message);
  return Failure(error.toString());
}
''')

add('lib/core/network/api_result.dart', '''
sealed class ApiResult<T> {
  const ApiResult();
}
class ApiSuccess<T> extends ApiResult<T> { final T data; const ApiSuccess(this.data); }
class ApiError<T> extends ApiResult<T> { final String message; const ApiError(this.message); }
''')
add('lib/core/network/interceptors/auth_interceptor.dart', '''
import 'package:dio/dio.dart';

import '../../storage/secure_storage_service.dart';

class AuthInterceptor extends Interceptor {
  final SecureStorageService secureStorageService;
  AuthInterceptor(this.secureStorageService);

  @override
  Future<void> onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    final token = await secureStorageService.read('token');
    if (token != null && token.isNotEmpty) {
      options.headers['Authorization'] = 'Bearer $token';
    }
    handler.next(options);
  }
}
''')
add('lib/core/network/interceptors/logging_interceptor.dart', '''
import 'package:dio/dio.dart';
import '../../utils/app_logger.dart';

class LoggingInterceptor extends Interceptor {
  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) {
    AppLogger.log('REQ ${options.method} ${options.path}');
    handler.next(options);
  }

  @override
  void onResponse(Response response, ResponseInterceptorHandler handler) {
    AppLogger.log('RES ${response.statusCode} ${response.requestOptions.path}');
    handler.next(response);
  }

  @override
  void onError(DioException err, ErrorInterceptorHandler handler) {
    AppLogger.log('ERR ${err.message}');
    handler.next(err);
  }
}
''')
add('lib/core/network/interceptors/retry_interceptor.dart', '''
import 'package:dio/dio.dart';

class RetryInterceptor extends Interceptor {
  final Dio dio;
  RetryInterceptor(this.dio);

  @override
  Future<void> onError(DioException err, ErrorInterceptorHandler handler) async {
    if (err.type == DioExceptionType.connectionTimeout || err.type == DioExceptionType.receiveTimeout) {
      try {
        final response = await dio.fetch(err.requestOptions);
        return handler.resolve(response);
      } catch (_) {}
    }
    handler.next(err);
  }
}
''')
add('lib/core/network/interceptors/session_interceptor.dart', '''
import 'package:dio/dio.dart';

class SessionInterceptor extends Interceptor {
  final String sessionId;
  SessionInterceptor(this.sessionId);

  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) {
    options.headers['X-Session-Id'] = sessionId;
    handler.next(options);
  }
}
''')
add('lib/core/network/dio_client.dart', '''
import 'package:dio/dio.dart';

import '../../app/config/app_config.dart';
import '../constants/api_constants.dart';
import '../storage/secure_storage_service.dart';
import 'interceptors/auth_interceptor.dart';
import 'interceptors/logging_interceptor.dart';
import 'interceptors/retry_interceptor.dart';

class DioClient {
  final Dio dio;
  DioClient._(this.dio);

  factory DioClient(AppConfig config, SecureStorageService secureStorageService) {
    final dio = Dio(BaseOptions(
      baseUrl: config.apiBaseUrl,
      connectTimeout: const Duration(seconds: ApiConstants.timeoutSeconds),
      receiveTimeout: const Duration(seconds: ApiConstants.timeoutSeconds),
    ));
    dio.interceptors.addAll([
      AuthInterceptor(secureStorageService),
      LoggingInterceptor(),
      RetryInterceptor(dio),
    ]);
    return DioClient._(dio);
  }
}
''')

add('lib/core/storage/secure_storage_service.dart', '''
import 'package:flutter_secure_storage/flutter_secure_storage.dart';

class SecureStorageService {
  final FlutterSecureStorage _storage = const FlutterSecureStorage();

  Future<void> write(String key, String value) => _storage.write(key: key, value: value);
  Future<String?> read(String key) => _storage.read(key: key);
  Future<void> delete(String key) => _storage.delete(key: key);
  Future<void> deleteAll() => _storage.deleteAll();
}
''')
add('lib/core/storage/shared_prefs_service.dart', '''
import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

class SharedPrefsService {
  Future<SharedPreferences> get _prefs async => SharedPreferences.getInstance();

  Future<void> setBool(String key, bool value) async => (await _prefs).setBool(key, value);
  Future<bool?> getBool(String key) async => (await _prefs).getBool(key);
  Future<void> setString(String key, String value) async => (await _prefs).setString(key, value);
  Future<String?> getString(String key) async => (await _prefs).getString(key);
  Future<void> setJson(String key, Object value) async => (await _prefs).setString(key, jsonEncode(value));
  Future<String?> getJson(String key) async => (await _prefs).getString(key);
  Future<void> remove(String key) async => (await _prefs).remove(key);
  Future<void> clear() async => (await _prefs).clear();
}
''')
add('lib/core/storage/local_cache_service.dart', '''
class LocalCacheService {
  final Map<String, Object?> _cache = {};
  T? get<T>(String key) => _cache[key] as T?;
  void set(String key, Object? value) => _cache[key] = value;
  void clear() => _cache.clear();
}
''')
add('lib/core/utils/date_formatter.dart', '''
import 'package:intl/intl.dart';

class DateFormatter {
  static String short(DateTime date) => DateFormat('dd/MM/yyyy').format(date);
  static String shortDateTime(DateTime date) => DateFormat('dd/MM/yyyy HH:mm').format(date);
}
''')
add('lib/core/utils/validators.dart', '''
class Validators {
  static String? required(String? value, {String field = 'Field'}) {
    if (value == null || value.trim().isEmpty) return '$field is required';
    return null;
  }
}
''')
add('lib/core/utils/debounce.dart', '''
import 'dart:async';

class Debounce {
  Debounce(this.duration);
  final Duration duration;
  Timer? _timer;
  void call(void Function() action) {
    _timer?.cancel();
    _timer = Timer(duration, action);
  }
}
''')
add('lib/core/utils/app_logger.dart', '''
import 'dart:developer';

class AppLogger {
  static void log(String message) => developer.log(message, name: 'TDMUHealthApp');
}
''')

# Widgets
add('lib/core/widgets/app_button.dart', '''
import 'package:flutter/material.dart';

class AppButton extends StatelessWidget {
  final String label;
  final VoidCallback? onPressed;
  final bool isLoading;
  const AppButton({super.key, required this.label, this.onPressed, this.isLoading = false});

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: double.infinity,
      child: FilledButton(
        onPressed: isLoading ? null : onPressed,
        child: isLoading
            ? const SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2))
            : Text(label),
      ),
    );
  }
}
''')
add('lib/core/widgets/app_text_field.dart', '''
import 'package:flutter/material.dart';

class AppTextField extends StatelessWidget {
  final TextEditingController controller;
  final String hintText;
  final int maxLines;
  const AppTextField({super.key, required this.controller, required this.hintText, this.maxLines = 1});

  @override
  Widget build(BuildContext context) {
    return TextField(
      controller: controller,
      maxLines: maxLines,
      decoration: InputDecoration(hintText: hintText, border: const OutlineInputBorder()),
    );
  }
}
''')
add('lib/core/widgets/app_loading.dart', "import 'package:flutter/material.dart';\nclass AppLoading extends StatelessWidget { const AppLoading({super.key}); @override Widget build(BuildContext context)=>const Center(child:CircularProgressIndicator()); }\n")
add('lib/core/widgets/app_error_view.dart', "import 'package:flutter/material.dart';\nclass AppErrorView extends StatelessWidget { final String message; const AppErrorView({super.key, required this.message}); @override Widget build(BuildContext context)=>Center(child:Text(message)); }\n")
add('lib/core/widgets/app_empty_view.dart', "import 'package:flutter/material.dart';\nclass AppEmptyView extends StatelessWidget { final String message; const AppEmptyView({super.key, required this.message}); @override Widget build(BuildContext context)=>Center(child:Text(message)); }\n")
add('lib/core/widgets/confirmation_dialog.dart', '''
import 'package:flutter/material.dart';

Future<bool?> showConfirmationDialog(BuildContext context, {required String title, required String content}) {
  return showDialog<bool>(
    context: context,
    builder: (_) => AlertDialog(
      title: Text(title),
      content: Text(content),
      actions: [
        TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Cancel')),
        FilledButton(onPressed: () => Navigator.pop(context, true), child: const Text('OK')),
      ],
    ),
  );
}
''')
add('lib/core/widgets/section_card.dart', '''
import 'package:flutter/material.dart';

class SectionCard extends StatelessWidget {
  final Widget child;
  final String? title;
  const SectionCard({super.key, this.title, required this.child});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          if (title != null) ...[Text(title!, style: Theme.of(context).textTheme.titleMedium), const SizedBox(height: 12)],
          child,
        ]),
      ),
    );
  }
}
''')

# Shared
for p in ['lib/shared/models/.gitkeep','lib/shared/enums/.gitkeep','lib/shared/extensions/.gitkeep','lib/shared/mixins/.gitkeep']:
    add(p,'')

# DI
add('lib/core/di/injector.dart', '''
import 'package:get_it/get_it.dart';

import '../../app/config/app_config.dart';
import '../../features/auth_session/data/datasources/session_local_data_source.dart';
import '../../features/auth_session/data/repositories/session_repository_impl.dart';
import '../../features/auth_session/domain/repositories/session_repository.dart';
import '../../features/auth_session/domain/usecases/clear_session.dart';
import '../../features/auth_session/domain/usecases/create_anonymous_session.dart';
import '../../features/auth_session/domain/usecases/restore_session.dart';
import '../../features/chat/data/datasources/chat_local_data_source.dart';
import '../../features/chat/data/datasources/chat_remote_data_source.dart';
import '../../features/chat/data/repositories/chat_repository_impl.dart';
import '../../features/chat/domain/repositories/chat_repository.dart';
import '../../features/chat/domain/usecases/create_chat_session.dart';
import '../../features/chat/domain/usecases/get_chat_history.dart';
import '../../features/chat/domain/usecases/send_message.dart';
import '../../features/chat/domain/usecases/submit_chat_feedback.dart';
import '../../features/mood_tracker/data/datasources/mood_local_data_source.dart';
import '../../features/mood_tracker/data/repositories/mood_repository_impl.dart';
import '../../features/mood_tracker/domain/repositories/mood_repository.dart';
import '../../features/mood_tracker/domain/usecases/delete_mood_entry.dart';
import '../../features/mood_tracker/domain/usecases/get_mood_history.dart';
import '../../features/mood_tracker/domain/usecases/save_mood_entry.dart';
import '../../features/onboarding/data/datasources/onboarding_local_data_source.dart';
import '../../features/onboarding/data/datasources/onboarding_remote_data_source.dart';
import '../../features/onboarding/data/repositories/onboarding_repository_impl.dart';
import '../../features/onboarding/domain/repositories/onboarding_repository.dart';
import '../../features/onboarding/domain/usecases/get_consent_status.dart';
import '../../features/onboarding/domain/usecases/submit_consent.dart';
import '../../features/resources/data/datasources/resource_local_data_source.dart';
import '../../features/resources/data/repositories/resource_repository_impl.dart';
import '../../features/resources/domain/repositories/resource_repository.dart';
import '../../features/wellbeing/data/datasources/wellbeing_local_data_source.dart';
import '../../features/wellbeing/data/repositories/wellbeing_repository_impl.dart';
import '../../features/wellbeing/domain/repositories/wellbeing_repository.dart';
import '../../core/network/dio_client.dart';
import '../storage/local_cache_service.dart';
import '../storage/secure_storage_service.dart';
import '../storage/shared_prefs_service.dart';

final sl = GetIt.instance;

Future<void> configureDependencies() async {
  sl.registerLazySingleton(AppConfig.fromEnv);
  sl.registerLazySingleton(SecureStorageService.new);
  sl.registerLazySingleton(SharedPrefsService.new);
  sl.registerLazySingleton(LocalCacheService.new);
  sl.registerLazySingleton(() => DioClient(sl<AppConfig>(), sl<SecureStorageService>()));

  sl.registerLazySingleton(OnboardingLocalDataSource.new);
  sl.registerLazySingleton(OnboardingRemoteDataSource.new);
  sl.registerLazySingleton<OnboardingRepository>(() => OnboardingRepositoryImpl(sl(), sl()));
  sl.registerLazySingleton(() => GetConsentStatus(sl()));
  sl.registerLazySingleton(() => SubmitConsent(sl()));

  sl.registerLazySingleton(SessionLocalDataSource.new);
  sl.registerLazySingleton<SessionRepository>(() => SessionRepositoryImpl(sl()));
  sl.registerLazySingleton(() => CreateAnonymousSession(sl()));
  sl.registerLazySingleton(() => RestoreSession(sl()));
  sl.registerLazySingleton(() => ClearSession(sl()));

  sl.registerLazySingleton(() => ChatRemoteDataSource(sl()));
  sl.registerLazySingleton(ChatLocalDataSource.new);
  sl.registerLazySingleton<ChatRepository>(() => ChatRepositoryImpl(sl(), sl()));
  sl.registerLazySingleton(() => SendMessage(sl()));
  sl.registerLazySingleton(() => GetChatHistory(sl()));
  sl.registerLazySingleton(() => CreateChatSession(sl()));
  sl.registerLazySingleton(() => SubmitChatFeedback(sl()));

  sl.registerLazySingleton(MoodLocalDataSource.new);
  sl.registerLazySingleton<MoodRepository>(() => MoodRepositoryImpl(sl()));
  sl.registerLazySingleton(() => SaveMoodEntry(sl()));
  sl.registerLazySingleton(() => GetMoodHistory(sl()));
  sl.registerLazySingleton(() => DeleteMoodEntry(sl()));

  sl.registerLazySingleton(ResourceLocalDataSource.new);
  sl.registerLazySingleton<ResourceRepository>(() => ResourceRepositoryImpl(sl()));

  sl.registerLazySingleton(WellbeingLocalDataSource.new);
  sl.registerLazySingleton<WellbeingRepository>(() => WellbeingRepositoryImpl(sl()));
}
''')

# Helper generators for simple entities/models/usecases

def entity_file(path, body): add(path, body)

# Splash
add('lib/features/splash/domain/.gitkeep','')
add('lib/features/splash/presentation/controllers/splash_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/di/injector.dart';
import '../../../auth_session/domain/usecases/restore_session.dart';
import '../../../onboarding/domain/usecases/get_consent_status.dart';

final splashControllerProvider = Provider((ref) => SplashController());

class SplashController {
  Future<String> resolveNextRoute() async {
    final consented = await sl<GetConsentStatus>().call();
    if (!consented) return RouteNames.welcome;
    final session = await sl<RestoreSession>().call();
    return session == null ? RouteNames.welcome : RouteNames.home;
  }
}
''')
add('lib/features/splash/presentation/pages/splash_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../core/widgets/app_loading.dart';
import '../controllers/splash_controller.dart';

class SplashPage extends ConsumerStatefulWidget {
  const SplashPage({super.key});

  @override
  ConsumerState<SplashPage> createState() => _SplashPageState();
}

class _SplashPageState extends ConsumerState<SplashPage> {
  @override
  void initState() {
    super.initState();
    Future.microtask(() async {
      final next = await ref.read(splashControllerProvider).resolveNextRoute();
      if (mounted) context.go(next);
    });
  }

  @override
  Widget build(BuildContext context) => const Scaffold(body: AppLoading());
}
''')

# Onboarding
add('lib/features/onboarding/domain/entities/consent_entity.dart', '''
class ConsentEntity {
  final bool acceptedPrivacy;
  final bool acceptedSupportScope;
  final bool acceptedEmergencyNotice;
  const ConsentEntity({required this.acceptedPrivacy, required this.acceptedSupportScope, required this.acceptedEmergencyNotice});

  bool get isValid => acceptedPrivacy && acceptedSupportScope && acceptedEmergencyNotice;
}
''')
add('lib/features/onboarding/domain/repositories/onboarding_repository.dart', '''
import '../entities/consent_entity.dart';

abstract class OnboardingRepository {
  Future<bool> getConsentStatus();
  Future<void> submitConsent(ConsentEntity consent);
}
''')
add('lib/features/onboarding/domain/usecases/get_consent_status.dart', '''
import '../repositories/onboarding_repository.dart';

class GetConsentStatus {
  final OnboardingRepository repository;
  GetConsentStatus(this.repository);
  Future<bool> call() => repository.getConsentStatus();
}
''')
add('lib/features/onboarding/domain/usecases/submit_consent.dart', '''
import '../entities/consent_entity.dart';
import '../repositories/onboarding_repository.dart';

class SubmitConsent {
  final OnboardingRepository repository;
  SubmitConsent(this.repository);
  Future<void> call(ConsentEntity consent) => repository.submitConsent(consent);
}
''')
add('lib/features/onboarding/data/models/consent_model.dart', '''
import '../../domain/entities/consent_entity.dart';

class ConsentModel extends ConsentEntity {
  const ConsentModel({required super.acceptedPrivacy, required super.acceptedSupportScope, required super.acceptedEmergencyNotice});

  Map<String, dynamic> toJson() => {
    'acceptedPrivacy': acceptedPrivacy,
    'acceptedSupportScope': acceptedSupportScope,
    'acceptedEmergencyNotice': acceptedEmergencyNotice,
  };
}
''')
add('lib/features/onboarding/data/datasources/onboarding_local_data_source.dart', '''
import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';

class OnboardingLocalDataSource {
  final SharedPrefsService _prefs = sl<SharedPrefsService>();
  Future<bool> getConsentStatus() async => await _prefs.getBool(StorageKeys.consentAccepted) ?? false;
  Future<void> saveConsentStatus(bool value) => _prefs.setBool(StorageKeys.consentAccepted, value);
}
''')
add('lib/features/onboarding/data/datasources/onboarding_remote_data_source.dart', '''
import '../models/consent_model.dart';

class OnboardingRemoteDataSource {
  Future<void> submitConsent(ConsentModel consent) async {
    await Future.delayed(const Duration(milliseconds: 400));
  }
}
''')
add('lib/features/onboarding/data/repositories/onboarding_repository_impl.dart', '''
import '../../domain/entities/consent_entity.dart';
import '../../domain/repositories/onboarding_repository.dart';
import '../datasources/onboarding_local_data_source.dart';
import '../datasources/onboarding_remote_data_source.dart';
import '../models/consent_model.dart';

class OnboardingRepositoryImpl implements OnboardingRepository {
  final OnboardingLocalDataSource local;
  final OnboardingRemoteDataSource remote;
  OnboardingRepositoryImpl(this.local, this.remote);

  @override
  Future<bool> getConsentStatus() => local.getConsentStatus();

  @override
  Future<void> submitConsent(ConsentEntity consent) async {
    final model = ConsentModel(
      acceptedPrivacy: consent.acceptedPrivacy,
      acceptedSupportScope: consent.acceptedSupportScope,
      acceptedEmergencyNotice: consent.acceptedEmergencyNotice,
    );
    await remote.submitConsent(model);
    await local.saveConsentStatus(true);
  }
}
''')
add('lib/features/onboarding/presentation/controllers/onboarding_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/consent_entity.dart';
import '../../domain/usecases/submit_consent.dart';

final onboardingControllerProvider = StateNotifierProvider<OnboardingController, AsyncValue<void>>((ref) => OnboardingController());

class OnboardingController extends StateNotifier<AsyncValue<void>> {
  OnboardingController() : super(const AsyncData(null));

  Future<void> submit(ConsentEntity consent) async {
    state = const AsyncLoading();
    state = await AsyncValue.guard(() => sl<SubmitConsent>().call(consent));
  }
}
''')
add('lib/features/onboarding/presentation/widgets/consent_checkbox_group.dart', '''
import 'package:flutter/material.dart';

class ConsentCheckboxGroup extends StatelessWidget {
  final bool privacy;
  final bool scope;
  final bool emergency;
  final ValueChanged<bool?> onPrivacyChanged;
  final ValueChanged<bool?> onScopeChanged;
  final ValueChanged<bool?> onEmergencyChanged;

  const ConsentCheckboxGroup({super.key, required this.privacy, required this.scope, required this.emergency, required this.onPrivacyChanged, required this.onScopeChanged, required this.onEmergencyChanged});

  @override
  Widget build(BuildContext context) {
    return Column(children: [
      CheckboxListTile(value: privacy, onChanged: onPrivacyChanged, title: const Text('I agree to the privacy notice.')),
      CheckboxListTile(value: scope, onChanged: onScopeChanged, title: const Text('I understand this app is level-1 support only.')),
      CheckboxListTile(value: emergency, onChanged: onEmergencyChanged, title: const Text('I understand crisis cases will be redirected to emergency support.')),
    ]);
  }
}
''')
add('lib/features/onboarding/presentation/pages/welcome_page.dart', '''
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';

class WelcomePage extends StatelessWidget {
  const WelcomePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Padding(
        padding: const EdgeInsets.all(24),
        child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
          const Icon(Icons.favorite, size: 72),
          const SizedBox(height: 16),
          Text('Welcome to TDMU Health App', style: Theme.of(context).textTheme.headlineSmall),
          const SizedBox(height: 8),
          const Text('A safe companion for wellbeing, mood tracking, helpful resources, and crisis redirection.'),
          const SizedBox(height: 24),
          AppButton(label: 'Get Started', onPressed: () => context.push(RouteNames.privacy)),
        ]),
      ),
    );
  }
}
''')
add('lib/features/onboarding/presentation/pages/privacy_notice_page.dart', '''
import 'package:flutter/material.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';

class PrivacyNoticePage extends StatelessWidget {
  const PrivacyNoticePage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Privacy Notice')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          const Expanded(
            child: SingleChildScrollView(
              child: Text('We store minimal data, support anonymous sessions, allow opt-out, and surface emergency information for crisis content. Personal identifiers should not be shared in chat.'),
            ),
          ),
          AppButton(label: 'Continue', onPressed: () => context.push(RouteNames.consent)),
        ]),
      ),
    );
  }
}
''')
add('lib/features/onboarding/presentation/pages/consent_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/widgets/app_button.dart';
import '../../../auth_session/domain/usecases/create_anonymous_session.dart';
import '../../domain/entities/consent_entity.dart';
import '../controllers/onboarding_controller.dart';
import '../widgets/consent_checkbox_group.dart';

class ConsentPage extends ConsumerStatefulWidget {
  const ConsentPage({super.key});

  @override
  ConsumerState<ConsentPage> createState() => _ConsentPageState();
}

class _ConsentPageState extends ConsumerState<ConsentPage> {
  bool privacy = false;
  bool scope = false;
  bool emergency = false;

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(onboardingControllerProvider);
    ref.listen(onboardingControllerProvider, (_, next) async {
      if (next is AsyncData<void>) {
        await sl<CreateAnonymousSession>().call();
        if (mounted) context.go(RouteNames.home);
      }
    });
    return Scaffold(
      appBar: AppBar(title: const Text('Consent')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          ConsentCheckboxGroup(
            privacy: privacy,
            scope: scope,
            emergency: emergency,
            onPrivacyChanged: (v) => setState(() => privacy = v ?? false),
            onScopeChanged: (v) => setState(() => scope = v ?? false),
            onEmergencyChanged: (v) => setState(() => emergency = v ?? false),
          ),
          const Spacer(),
          AppButton(
            label: 'Agree and Continue',
            isLoading: state.isLoading,
            onPressed: () {
              final consent = ConsentEntity(acceptedPrivacy: privacy, acceptedSupportScope: scope, acceptedEmergencyNotice: emergency);
              if (!consent.isValid) {
                ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please accept all consent items.')));
                return;
              }
              ref.read(onboardingControllerProvider.notifier).submit(consent);
            },
          ),
        ]),
      ),
    );
  }
}
''')

# Auth Session
add('lib/features/auth_session/domain/entities/session_entity.dart', '''
class SessionEntity {
  final String sessionId;
  final DateTime createdAt;
  const SessionEntity({required this.sessionId, required this.createdAt});
}
''')
add('lib/features/auth_session/domain/repositories/session_repository.dart', '''
import '../entities/session_entity.dart';

abstract class SessionRepository {
  Future<SessionEntity> createAnonymousSession();
  Future<SessionEntity?> restoreSession();
  Future<void> clearSession();
}
''')
add('lib/features/auth_session/domain/usecases/create_anonymous_session.dart', '''
import '../entities/session_entity.dart';
import '../repositories/session_repository.dart';

class CreateAnonymousSession {
  final SessionRepository repository;
  CreateAnonymousSession(this.repository);
  Future<SessionEntity> call() => repository.createAnonymousSession();
}
''')
add('lib/features/auth_session/domain/usecases/restore_session.dart', '''
import '../entities/session_entity.dart';
import '../repositories/session_repository.dart';

class RestoreSession {
  final SessionRepository repository;
  RestoreSession(this.repository);
  Future<SessionEntity?> call() => repository.restoreSession();
}
''')
add('lib/features/auth_session/domain/usecases/clear_session.dart', '''
import '../repositories/session_repository.dart';

class ClearSession {
  final SessionRepository repository;
  ClearSession(this.repository);
  Future<void> call() => repository.clearSession();
}
''')
add('lib/features/auth_session/data/datasources/session_local_data_source.dart', '''
import 'package:uuid/uuid.dart';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../domain/entities/session_entity.dart';

class SessionLocalDataSource {
  final SharedPrefsService _prefs = sl<SharedPrefsService>();
  final _uuid = const Uuid();

  Future<SessionEntity> createAnonymousSession() async {
    final session = SessionEntity(sessionId: _uuid.v4(), createdAt: DateTime.now());
    await _prefs.setString(StorageKeys.sessionId, session.sessionId);
    return session;
  }

  Future<SessionEntity?> restoreSession() async {
    final sessionId = await _prefs.getString(StorageKeys.sessionId);
    if (sessionId == null || sessionId.isEmpty) return null;
    return SessionEntity(sessionId: sessionId, createdAt: DateTime.now());
  }

  Future<void> clearSession() => _prefs.remove(StorageKeys.sessionId);
}
''')
add('lib/features/auth_session/data/repositories/session_repository_impl.dart', '''
import '../../domain/entities/session_entity.dart';
import '../../domain/repositories/session_repository.dart';
import '../datasources/session_local_data_source.dart';

class SessionRepositoryImpl implements SessionRepository {
  final SessionLocalDataSource local;
  SessionRepositoryImpl(this.local);

  @override
  Future<void> clearSession() => local.clearSession();

  @override
  Future<SessionEntity> createAnonymousSession() => local.createAnonymousSession();

  @override
  Future<SessionEntity?> restoreSession() => local.restoreSession();
}
''')
add('lib/features/auth_session/presentation/.gitkeep','')

# Home
add('lib/features/home/domain/.gitkeep','')
add('lib/features/home/data/.gitkeep','')
add('lib/features/home/presentation/controllers/home_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

final homeControllerProvider = Provider((ref) => HomeController());

class HomeController {
  String wellbeingSummary() => 'You have checked in 3 times this week. Keep going.';
}
''')
add('lib/features/home/presentation/widgets/quick_action_card.dart', '''
import 'package:flutter/material.dart';

class QuickActionCard extends StatelessWidget {
  final IconData icon;
  final String title;
  final VoidCallback onTap;
  const QuickActionCard({super.key, required this.icon, required this.title, required this.onTap});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: InkWell(
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [Icon(icon, size: 32), const SizedBox(height: 8), Text(title, textAlign: TextAlign.center)]),
        ),
      ),
    );
  }
}
''')
add('lib/features/home/presentation/widgets/wellbeing_summary_card.dart', '''
import 'package:flutter/material.dart';

class WellbeingSummaryCard extends StatelessWidget {
  final String summary;
  const WellbeingSummaryCard({super.key, required this.summary});

  @override
  Widget build(BuildContext context) => Card(child: Padding(padding: const EdgeInsets.all(16), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text('Wellbeing Summary', style: Theme.of(context).textTheme.titleMedium), const SizedBox(height: 8), Text(summary)])));
}
''')
add('lib/features/home/presentation/widgets/emergency_banner.dart', '''
import 'package:flutter/material.dart';

class EmergencyBanner extends StatelessWidget {
  final VoidCallback onTap;
  const EmergencyBanner({super.key, required this.onTap});

  @override
  Widget build(BuildContext context) => Card(color: Theme.of(context).colorScheme.errorContainer, child: ListTile(leading: const Icon(Icons.warning_amber), title: const Text('Need urgent support?'), subtitle: const Text('View hotline and emergency guidance.'), onTap: onTap));
}
''')
add('lib/features/home/presentation/pages/home_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../controllers/home_controller.dart';
import '../widgets/emergency_banner.dart';
import '../widgets/quick_action_card.dart';
import '../widgets/wellbeing_summary_card.dart';

class HomePage extends ConsumerWidget {
  const HomePage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final controller = ref.watch(homeControllerProvider);
    return Scaffold(
      appBar: AppBar(title: const Text('TDMU Health App')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          EmergencyBanner(onTap: () => context.push(RouteNames.emergency)),
          const SizedBox(height: 12),
          WellbeingSummaryCard(summary: controller.wellbeingSummary()),
          const SizedBox(height: 12),
          GridView.count(
            shrinkWrap: true,
            physics: const NeverScrollableScrollPhysics(),
            crossAxisCount: 2,
            childAspectRatio: 1.2,
            children: [
              QuickActionCard(icon: Icons.chat_bubble_outline, title: 'Chat', onTap: () => context.push(RouteNames.chat)),
              QuickActionCard(icon: Icons.mood, title: 'Mood Tracker', onTap: () => context.push(RouteNames.mood)),
              QuickActionCard(icon: Icons.assessment_outlined, title: 'Assessment', onTap: () => context.push(RouteNames.wellbeing)),
              QuickActionCard(icon: Icons.menu_book_outlined, title: 'Resources', onTap: () => context.push(RouteNames.resources)),
            ],
          ),
        ]),
      ),
      drawer: Drawer(child: ListView(children: [const DrawerHeader(child: Text('Menu')), ListTile(title: const Text('Settings'), onTap: () => context.push(RouteNames.settings))])),
    );
  }
}
''')

# Chat
add('lib/features/chat/domain/entities/chat_message_entity.dart', '''
class ChatMessageEntity {
  final String id;
  final String text;
  final bool isUser;
  final DateTime timestamp;
  final bool isCrisis;
  final List<String> citations;

  const ChatMessageEntity({required this.id, required this.text, required this.isUser, required this.timestamp, this.isCrisis = false, this.citations = const []});
}
''')
add('lib/features/chat/domain/entities/chat_session_entity.dart', '''
class ChatSessionEntity {
  final String id;
  const ChatSessionEntity(this.id);
}
''')
add('lib/features/chat/domain/entities/chat_feedback_entity.dart', '''
class ChatFeedbackEntity {
  final String messageId;
  final bool helpful;
  const ChatFeedbackEntity({required this.messageId, required this.helpful});
}
''')
add('lib/features/chat/domain/repositories/chat_repository.dart', '''
import '../entities/chat_feedback_entity.dart';
import '../entities/chat_message_entity.dart';
import '../entities/chat_session_entity.dart';

abstract class ChatRepository {
  Future<ChatSessionEntity> createSession();
  Future<List<ChatMessageEntity>> getHistory();
  Future<ChatMessageEntity> sendMessage(String message);
  Future<void> submitFeedback(ChatFeedbackEntity feedback);
}
''')
add('lib/features/chat/domain/usecases/send_message.dart', "import '../entities/chat_message_entity.dart';\nimport '../repositories/chat_repository.dart';\nclass SendMessage { final ChatRepository repository; SendMessage(this.repository); Future<ChatMessageEntity> call(String message)=>repository.sendMessage(message); }\n")
add('lib/features/chat/domain/usecases/get_chat_history.dart', "import '../entities/chat_message_entity.dart';\nimport '../repositories/chat_repository.dart';\nclass GetChatHistory { final ChatRepository repository; GetChatHistory(this.repository); Future<List<ChatMessageEntity>> call()=>repository.getHistory(); }\n")
add('lib/features/chat/domain/usecases/create_chat_session.dart', "import '../entities/chat_session_entity.dart';\nimport '../repositories/chat_repository.dart';\nclass CreateChatSession { final ChatRepository repository; CreateChatSession(this.repository); Future<ChatSessionEntity> call()=>repository.createSession(); }\n")
add('lib/features/chat/domain/usecases/submit_chat_feedback.dart', "import '../entities/chat_feedback_entity.dart';\nimport '../repositories/chat_repository.dart';\nclass SubmitChatFeedback { final ChatRepository repository; SubmitChatFeedback(this.repository); Future<void> call(ChatFeedbackEntity feedback)=>repository.submitFeedback(feedback); }\n")
add('lib/features/chat/data/models/chat_message_model.dart', '''
import '../../domain/entities/chat_message_entity.dart';

class ChatMessageModel extends ChatMessageEntity {
  const ChatMessageModel({required super.id, required super.text, required super.isUser, required super.timestamp, super.isCrisis, super.citations});
}
''')
add('lib/features/chat/data/models/chat_session_model.dart', "import '../../domain/entities/chat_session_entity.dart';\nclass ChatSessionModel extends ChatSessionEntity { const ChatSessionModel(super.id); }\n")
add('lib/features/chat/data/models/chat_feedback_model.dart', "import '../../domain/entities/chat_feedback_entity.dart';\nclass ChatFeedbackModel extends ChatFeedbackEntity { const ChatFeedbackModel({required super.messageId, required super.helpful}); }\n")
add('lib/features/chat/data/datasources/chat_local_data_source.dart', '''
import '../../../../core/di/injector.dart';
import '../../../../core/storage/local_cache_service.dart';
import '../models/chat_message_model.dart';

class ChatLocalDataSource {
  final LocalCacheService _cache = sl<LocalCacheService>();

  List<ChatMessageModel> getMessages() => _cache.get<List<ChatMessageModel>>('chatMessages') ?? [];

  Future<void> saveMessages(List<ChatMessageModel> messages) async => _cache.set('chatMessages', messages);
}
''')
add('lib/features/chat/data/datasources/chat_remote_data_source.dart', '''
import 'package:uuid/uuid.dart';

import '../../../../core/constants/risk_constants.dart';
import '../../../../core/network/dio_client.dart';
import '../models/chat_message_model.dart';
import '../models/chat_session_model.dart';

class ChatRemoteDataSource {
  final DioClient client;
  ChatRemoteDataSource(this.client);
  final _uuid = const Uuid();

  Future<ChatSessionModel> createSession() async {
    await Future.delayed(const Duration(milliseconds: 200));
    return ChatSessionModel(_uuid.v4());
  }

  Future<ChatMessageModel> sendMessage(String message) async {
    await Future.delayed(const Duration(milliseconds: 700));
    final lower = message.toLowerCase();
    final crisis = RiskConstants.riskyKeywords.any(lower.contains);
    final text = crisis
        ? 'It sounds like you may be in immediate distress. Please contact emergency support or a trusted person right now.'
        : 'Thanks for sharing. Try a short breathing exercise: inhale 4 seconds, hold 4 seconds, exhale 6 seconds. You can also explore our wellbeing resources.';
    return ChatMessageModel(
      id: _uuid.v4(),
      text: text,
      isUser: false,
      timestamp: DateTime.now(),
      isCrisis: crisis,
      citations: crisis ? ['Emergency protocol', 'Student support guidance'] : ['Breathing exercise', 'Wellbeing resources'],
    );
  }

  Future<void> submitFeedback(String messageId, bool helpful) async {
    await Future.delayed(const Duration(milliseconds: 150));
  }
}
''')
add('lib/features/chat/data/repositories/chat_repository_impl.dart', '''
import 'package:uuid/uuid.dart';

import '../../domain/entities/chat_feedback_entity.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../../domain/entities/chat_session_entity.dart';
import '../../domain/repositories/chat_repository.dart';
import '../datasources/chat_local_data_source.dart';
import '../datasources/chat_remote_data_source.dart';
import '../models/chat_message_model.dart';

class ChatRepositoryImpl implements ChatRepository {
  final ChatRemoteDataSource remote;
  final ChatLocalDataSource local;
  ChatRepositoryImpl(this.remote, this.local);
  final _uuid = const Uuid();

  @override
  Future<ChatSessionEntity> createSession() => remote.createSession();

  @override
  Future<List<ChatMessageEntity>> getHistory() async => local.getMessages();

  @override
  Future<ChatMessageEntity> sendMessage(String message) async {
    final userMessage = ChatMessageModel(id: _uuid.v4(), text: message, isUser: true, timestamp: DateTime.now());
    final history = [...local.getMessages(), userMessage];
    await local.saveMessages(history);
    final assistant = await remote.sendMessage(message);
    await local.saveMessages([...history, assistant]);
    return assistant;
  }

  @override
  Future<void> submitFeedback(ChatFeedbackEntity feedback) => remote.submitFeedback(feedback.messageId, feedback.helpful);
}
''')
add('lib/features/chat/presentation/controllers/chat_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../../domain/usecases/get_chat_history.dart';
import '../../domain/usecases/send_message.dart';

final chatControllerProvider = StateNotifierProvider<ChatController, AsyncValue<List<ChatMessageEntity>>>((ref) => ChatController()..loadHistory());

class ChatController extends StateNotifier<AsyncValue<List<ChatMessageEntity>>> {
  ChatController() : super(const AsyncLoading());

  Future<void> loadHistory() async {
    state = await AsyncValue.guard(() => sl<GetChatHistory>().call());
  }

  Future<void> send(String message) async {
    final current = state.value ?? [];
    final optimistic = [...current, ChatMessageEntity(id: DateTime.now().microsecondsSinceEpoch.toString(), text: message, isUser: true, timestamp: DateTime.now())];
    state = AsyncData(optimistic);
    try {
      final assistant = await sl<SendMessage>().call(message);
      state = AsyncData([...optimistic, assistant]);
    } catch (e, st) {
      state = AsyncError(e, st);
    }
  }
}
''')
add('lib/features/chat/presentation/widgets/chat_input.dart', '''
import 'package:flutter/material.dart';

class ChatInput extends StatelessWidget {
  final TextEditingController controller;
  final VoidCallback onSend;
  const ChatInput({super.key, required this.controller, required this.onSend});

  @override
  Widget build(BuildContext context) {
    return SafeArea(
      child: Row(children: [
        Expanded(child: TextField(controller: controller, decoration: const InputDecoration(hintText: 'Type a message...', border: OutlineInputBorder()))),
        const SizedBox(width: 8),
        IconButton(onPressed: onSend, icon: const Icon(Icons.send)),
      ]),
    );
  }
}
''')
add('lib/features/chat/presentation/widgets/message_bubble.dart', '''
import 'package:flutter/material.dart';

import '../../domain/entities/chat_message_entity.dart';

class MessageBubble extends StatelessWidget {
  final ChatMessageEntity message;
  const MessageBubble({super.key, required this.message});

  @override
  Widget build(BuildContext context) {
    final align = message.isUser ? CrossAxisAlignment.end : CrossAxisAlignment.start;
    final color = message.isUser ? Theme.of(context).colorScheme.primaryContainer : Theme.of(context).colorScheme.surfaceContainerHighest;
    return Column(crossAxisAlignment: align, children: [
      Container(
        margin: const EdgeInsets.symmetric(vertical: 4),
        padding: const EdgeInsets.all(12),
        decoration: BoxDecoration(color: color, borderRadius: BorderRadius.circular(16)),
        child: Text(message.text),
      ),
    ]);
  }
}
''')
add('lib/features/chat/presentation/widgets/typing_indicator.dart', "import 'package:flutter/material.dart';\nclass TypingIndicator extends StatelessWidget { const TypingIndicator({super.key}); @override Widget build(BuildContext context)=>const Padding(padding: EdgeInsets.all(8), child: Text('Assistant is typing...')); }\n")
add('lib/features/chat/presentation/widgets/citation_list.dart', '''
import 'package:flutter/material.dart';

class CitationList extends StatelessWidget {
  final List<String> citations;
  const CitationList({super.key, required this.citations});

  @override
  Widget build(BuildContext context) {
    if (citations.isEmpty) return const SizedBox.shrink();
    return Wrap(spacing: 8, children: citations.map((c) => Chip(label: Text(c))).toList());
  }
}
''')
add('lib/features/chat/presentation/widgets/crisis_alert_card.dart', '''
import 'package:flutter/material.dart';

class CrisisAlertCard extends StatelessWidget {
  final VoidCallback onTap;
  const CrisisAlertCard({super.key, required this.onTap});

  @override
  Widget build(BuildContext context) => Card(color: Theme.of(context).colorScheme.errorContainer, child: ListTile(leading: const Icon(Icons.local_hospital), title: const Text('Crisis alert detected'), subtitle: const Text('Tap here for urgent support and hotline information.'), onTap: onTap));
}
''')
add('lib/features/chat/presentation/pages/chat_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_loading.dart';
import '../controllers/chat_controller.dart';
import '../widgets/chat_input.dart';
import '../widgets/citation_list.dart';
import '../widgets/crisis_alert_card.dart';
import '../widgets/message_bubble.dart';

class ChatPage extends ConsumerStatefulWidget {
  const ChatPage({super.key});

  @override
  ConsumerState<ChatPage> createState() => _ChatPageState();
}

class _ChatPageState extends ConsumerState<ChatPage> {
  final controller = TextEditingController();

  @override
  void dispose() {
    controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final state = ref.watch(chatControllerProvider);
    final messages = state.valueOrNull ?? [];
    final last = messages.isNotEmpty ? messages.last : null;
    return Scaffold(
      appBar: AppBar(title: const Text('Chat Support')),
      body: Column(children: [
        if (state.isLoading && messages.isEmpty) const Expanded(child: AppLoading()) else Expanded(
          child: ListView.builder(
            reverse: false,
            padding: const EdgeInsets.all(16),
            itemCount: messages.length,
            itemBuilder: (_, index) {
              final msg = messages[index];
              return Column(crossAxisAlignment: msg.isUser ? CrossAxisAlignment.end : CrossAxisAlignment.start, children: [
                MessageBubble(message: msg),
                if (!msg.isUser) CitationList(citations: msg.citations),
              ]);
            },
          ),
        ),
        if (last?.isCrisis == true) CrisisAlertCard(onTap: () => context.push(RouteNames.emergency)),
        Padding(
          padding: const EdgeInsets.all(16),
          child: ChatInput(
            controller: controller,
            onSend: () {
              final text = controller.text.trim();
              if (text.isEmpty) return;
              ref.read(chatControllerProvider.notifier).send(text);
              controller.clear();
            },
          ),
        ),
      ]),
    );
  }
}
''')

# Mood Tracker
add('lib/features/mood_tracker/domain/entities/mood_entry_entity.dart', '''
class MoodEntryEntity {
  final String mood;
  final DateTime createdAt;
  const MoodEntryEntity({required this.mood, required this.createdAt});
}
''')
add('lib/features/mood_tracker/domain/repositories/mood_repository.dart', '''
import '../entities/mood_entry_entity.dart';

abstract class MoodRepository {
  Future<void> saveMoodEntry(MoodEntryEntity entry);
  Future<List<MoodEntryEntity>> getMoodHistory();
  Future<void> deleteMoodEntry(int index);
}
''')
add('lib/features/mood_tracker/domain/usecases/save_mood_entry.dart', "import '../entities/mood_entry_entity.dart';\nimport '../repositories/mood_repository.dart';\nclass SaveMoodEntry { final MoodRepository repository; SaveMoodEntry(this.repository); Future<void> call(MoodEntryEntity entry)=>repository.saveMoodEntry(entry); }\n")
add('lib/features/mood_tracker/domain/usecases/get_mood_history.dart', "import '../entities/mood_entry_entity.dart';\nimport '../repositories/mood_repository.dart';\nclass GetMoodHistory { final MoodRepository repository; GetMoodHistory(this.repository); Future<List<MoodEntryEntity>> call()=>repository.getMoodHistory(); }\n")
add('lib/features/mood_tracker/domain/usecases/delete_mood_entry.dart', "import '../repositories/mood_repository.dart';\nclass DeleteMoodEntry { final MoodRepository repository; DeleteMoodEntry(this.repository); Future<void> call(int index)=>repository.deleteMoodEntry(index); }\n")
add('lib/features/mood_tracker/data/datasources/mood_local_data_source.dart', '''
import 'dart:convert';

import '../../../../core/constants/storage_keys.dart';
import '../../../../core/di/injector.dart';
import '../../../../core/storage/shared_prefs_service.dart';
import '../../domain/entities/mood_entry_entity.dart';

class MoodLocalDataSource {
  final SharedPrefsService _prefs = sl<SharedPrefsService>();

  Future<void> save(MoodEntryEntity entry) async {
    final list = await getHistory();
    final updated = [...list, entry].map((e) => {'mood': e.mood, 'createdAt': e.createdAt.toIso8601String()}).toList();
    await _prefs.setString(StorageKeys.moodEntries, jsonEncode(updated));
  }

  Future<List<MoodEntryEntity>> getHistory() async {
    final raw = await _prefs.getString(StorageKeys.moodEntries);
    if (raw == null || raw.isEmpty) return [];
    final list = (jsonDecode(raw) as List).cast<Map<String, dynamic>>();
    return list.map((e) => MoodEntryEntity(mood: e['mood'] as String, createdAt: DateTime.parse(e['createdAt'] as String))).toList();
  }

  Future<void> delete(int index) async {
    final list = await getHistory();
    if (index < 0 || index >= list.length) return;
    list.removeAt(index);
    final updated = list.map((e) => {'mood': e.mood, 'createdAt': e.createdAt.toIso8601String()}).toList();
    await _prefs.setString(StorageKeys.moodEntries, jsonEncode(updated));
  }
}
''')
add('lib/features/mood_tracker/data/repositories/mood_repository_impl.dart', '''
import '../../domain/entities/mood_entry_entity.dart';
import '../../domain/repositories/mood_repository.dart';
import '../datasources/mood_local_data_source.dart';

class MoodRepositoryImpl implements MoodRepository {
  final MoodLocalDataSource local;
  MoodRepositoryImpl(this.local);

  @override
  Future<void> deleteMoodEntry(int index) => local.delete(index);

  @override
  Future<List<MoodEntryEntity>> getMoodHistory() => local.getHistory();

  @override
  Future<void> saveMoodEntry(MoodEntryEntity entry) => local.save(entry);
}
''')
add('lib/features/mood_tracker/presentation/controllers/mood_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/mood_entry_entity.dart';
import '../../domain/usecases/delete_mood_entry.dart';
import '../../domain/usecases/get_mood_history.dart';
import '../../domain/usecases/save_mood_entry.dart';

final moodControllerProvider = StateNotifierProvider<MoodController, AsyncValue<List<MoodEntryEntity>>>((ref) => MoodController()..load());

class MoodController extends StateNotifier<AsyncValue<List<MoodEntryEntity>>> {
  MoodController() : super(const AsyncLoading());

  Future<void> load() async {
    state = await AsyncValue.guard(() => sl<GetMoodHistory>().call());
  }

  Future<void> saveMood(String mood) async {
    await sl<SaveMoodEntry>().call(MoodEntryEntity(mood: mood, createdAt: DateTime.now()));
    await load();
  }

  Future<void> deleteAt(int index) async {
    await sl<DeleteMoodEntry>().call(index);
    await load();
  }
}
''')
add('lib/features/mood_tracker/presentation/widgets/mood_selector.dart', '''
import 'package:flutter/material.dart';

class MoodSelector extends StatelessWidget {
  final ValueChanged<String> onSelected;
  const MoodSelector({super.key, required this.onSelected});

  @override
  Widget build(BuildContext context) {
    final moods = const ['Happy', 'Calm', 'Okay', 'Stressed', 'Sad'];
    return Wrap(spacing: 8, children: moods.map((m) => ChoiceChip(label: Text(m), selected: false, onSelected: (_) => onSelected(m))).toList());
  }
}
''')
add('lib/features/mood_tracker/presentation/widgets/mood_chart_card.dart', '''
import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';

import '../../domain/entities/mood_entry_entity.dart';

class MoodChartCard extends StatelessWidget {
  final List<MoodEntryEntity> entries;
  const MoodChartCard({super.key, required this.entries});

  double _score(String mood) {
    switch (mood) {
      case 'Happy': return 5;
      case 'Calm': return 4;
      case 'Okay': return 3;
      case 'Stressed': return 2;
      default: return 1;
    }
  }

  @override
  Widget build(BuildContext context) {
    final spots = <FlSpot>[];
    for (var i = 0; i < entries.length; i++) {
      spots.add(FlSpot(i.toDouble(), _score(entries[i].mood)));
    }
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16),
        child: SizedBox(
          height: 220,
          child: LineChart(LineChartData(minY: 1, maxY: 5, lineBarsData: [LineChartBarData(spots: spots, isCurved: true)])),
        ),
      ),
    );
  }
}
''')
add('lib/features/mood_tracker/presentation/pages/mood_checkin_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../controllers/mood_controller.dart';
import '../widgets/mood_selector.dart';

class MoodCheckinPage extends ConsumerWidget {
  const MoodCheckinPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Scaffold(
      appBar: AppBar(title: const Text('Mood Check-in')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          const Text('How are you feeling right now?'),
          const SizedBox(height: 16),
          MoodSelector(onSelected: (mood) async {
            await ref.read(moodControllerProvider.notifier).saveMood(mood);
            if (context.mounted) context.push(RouteNames.moodHistory);
          }),
        ]),
      ),
    );
  }
}
''')
add('lib/features/mood_tracker/presentation/pages/mood_history_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/utils/date_formatter.dart';
import '../../../../core/widgets/app_empty_view.dart';
import '../controllers/mood_controller.dart';
import '../widgets/mood_chart_card.dart';

class MoodHistoryPage extends ConsumerWidget {
  const MoodHistoryPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(moodControllerProvider);
    final entries = state.valueOrNull ?? [];
    return Scaffold(
      appBar: AppBar(title: const Text('Mood History')),
      body: entries.isEmpty
          ? const AppEmptyView(message: 'No mood entries yet.')
          : ListView(
              padding: const EdgeInsets.all(16),
              children: [
                MoodChartCard(entries: entries),
                const SizedBox(height: 16),
                ...entries.asMap().entries.map((entry) => Card(child: ListTile(title: Text(entry.value.mood), subtitle: Text(DateFormatter.shortDateTime(entry.value.createdAt)), trailing: IconButton(icon: const Icon(Icons.delete_outline), onPressed: () => ref.read(moodControllerProvider.notifier).deleteAt(entry.key))))),
              ],
            ),
    );
  }
}
''')

# Wellbeing
add('lib/features/wellbeing/domain/entities/wellbeing_question_entity.dart', '''
class WellbeingQuestionEntity {
  final String question;
  const WellbeingQuestionEntity(this.question);
}
''')
add('lib/features/wellbeing/domain/repositories/wellbeing_repository.dart', '''
import '../entities/wellbeing_question_entity.dart';

abstract class WellbeingRepository {
  List<WellbeingQuestionEntity> getQuestions();
}
''')
add('lib/features/wellbeing/data/datasources/wellbeing_local_data_source.dart', '''
import '../../domain/entities/wellbeing_question_entity.dart';

class WellbeingLocalDataSource {
  List<WellbeingQuestionEntity> getQuestions() => const [
    WellbeingQuestionEntity('I have felt calm in the last week.'),
    WellbeingQuestionEntity('I have been sleeping well.'),
    WellbeingQuestionEntity('I can focus on my studies.'),
    WellbeingQuestionEntity('I feel supported by people around me.'),
    WellbeingQuestionEntity('I have healthy daily routines.'),
  ];
}
''')
add('lib/features/wellbeing/data/repositories/wellbeing_repository_impl.dart', '''
import '../../domain/entities/wellbeing_question_entity.dart';
import '../../domain/repositories/wellbeing_repository.dart';
import '../datasources/wellbeing_local_data_source.dart';

class WellbeingRepositoryImpl implements WellbeingRepository {
  final WellbeingLocalDataSource local;
  WellbeingRepositoryImpl(this.local);
  @override
  List<WellbeingQuestionEntity> getQuestions() => local.getQuestions();
}
''')
add('lib/features/wellbeing/presentation/controllers/wellbeing_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/wellbeing_question_entity.dart';
import '../../domain/repositories/wellbeing_repository.dart';

final wellbeingControllerProvider = Provider((ref) => WellbeingController(sl<WellbeingRepository>()));

class WellbeingController {
  final WellbeingRepository repository;
  WellbeingController(this.repository);

  List<WellbeingQuestionEntity> get questions => repository.getQuestions();
  int calculateScore(List<int> answers) => answers.fold(0, (sum, item) => sum + item);
}
''')
add('lib/features/wellbeing/presentation/widgets/assessment_form.dart', '''
import 'package:flutter/material.dart';

import '../../domain/entities/wellbeing_question_entity.dart';

class AssessmentForm extends StatelessWidget {
  final List<WellbeingQuestionEntity> questions;
  final List<int> answers;
  final ValueChanged<MapEntry<int, int>> onChanged;
  const AssessmentForm({super.key, required this.questions, required this.answers, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    return Column(
      children: questions.asMap().entries.map((entry) {
        final index = entry.key;
        final q = entry.value;
        return Card(
          child: Padding(
            padding: const EdgeInsets.all(12),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(q.question),
              Slider(value: answers[index].toDouble(), min: 0, max: 4, divisions: 4, label: answers[index].toString(), onChanged: (v) => onChanged(MapEntry(index, v.toInt()))),
            ]),
          ),
        );
      }).toList(),
    );
  }
}
''')
add('lib/features/wellbeing/presentation/widgets/score_card.dart', '''
import 'package:flutter/material.dart';

class ScoreCard extends StatelessWidget {
  final int score;
  const ScoreCard({super.key, required this.score});

  String get label {
    if (score >= 16) return 'Doing well';
    if (score >= 10) return 'Needs attention';
    return 'Please seek support';
  }

  @override
  Widget build(BuildContext context) => Card(child: Padding(padding: const EdgeInsets.all(16), child: Column(children: [Text('Score: $score', style: Theme.of(context).textTheme.headlineSmall), const SizedBox(height: 8), Text(label)])));
}
''')
add('lib/features/wellbeing/presentation/pages/wellbeing_assessment_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../../../app/router/route_names.dart';
import '../../../../core/widgets/app_button.dart';
import '../controllers/wellbeing_controller.dart';
import '../widgets/assessment_form.dart';

class WellbeingAssessmentPage extends ConsumerStatefulWidget {
  const WellbeingAssessmentPage({super.key});

  @override
  ConsumerState<WellbeingAssessmentPage> createState() => _WellbeingAssessmentPageState();
}

class _WellbeingAssessmentPageState extends ConsumerState<WellbeingAssessmentPage> {
  late List<int> answers;

  @override
  void initState() {
    super.initState();
    answers = List.filled(ref.read(wellbeingControllerProvider).questions.length, 2);
  }

  @override
  Widget build(BuildContext context) {
    final controller = ref.watch(wellbeingControllerProvider);
    return Scaffold(
      appBar: AppBar(title: const Text('Wellbeing Assessment')),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          AssessmentForm(
            questions: controller.questions,
            answers: answers,
            onChanged: (change) => setState(() => answers[change.key] = change.value),
          ),
          const SizedBox(height: 16),
          AppButton(label: 'View Result', onPressed: () => context.push(RouteNames.wellbeingResult, extra: controller.calculateScore(answers))),
        ]),
      ),
    );
  }
}
''')
add('lib/features/wellbeing/presentation/pages/wellbeing_result_page.dart', '''
import 'package:flutter/material.dart';

import '../widgets/score_card.dart';

class WellbeingResultPage extends StatelessWidget {
  final int score;
  const WellbeingResultPage({super.key, required this.score});

  @override
  Widget build(BuildContext context) {
    final note = score >= 16
        ? 'Keep maintaining healthy routines.'
        : score >= 10
            ? 'Try stress management resources and daily mood check-ins.'
            : 'Please consider contacting emergency or counseling support.';
    return Scaffold(
      appBar: AppBar(title: const Text('Assessment Result')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [ScoreCard(score: score), const SizedBox(height: 16), Text(note)]),
      ),
    );
  }
}
''')

# Resources
add('lib/features/resources/domain/entities/resource_entity.dart', '''
class ResourceEntity {
  final String id;
  final String title;
  final String category;
  final String content;
  const ResourceEntity({required this.id, required this.title, required this.category, required this.content});
}
''')
add('lib/features/resources/domain/repositories/resource_repository.dart', '''
import '../entities/resource_entity.dart';

abstract class ResourceRepository {
  List<ResourceEntity> getResources();
  ResourceEntity getById(String id);
}
''')
add('lib/features/resources/data/datasources/resource_local_data_source.dart', '''
import '../../domain/entities/resource_entity.dart';

class ResourceLocalDataSource {
  final List<ResourceEntity> _items = const [
    ResourceEntity(id: '1', title: 'Breathing for Calm', category: 'Relaxation', content: 'Take a slow inhale for 4 seconds, hold 4 seconds, exhale 6 seconds for 5 rounds.'),
    ResourceEntity(id: '2', title: 'Sleep Hygiene Basics', category: 'Lifestyle', content: 'Keep a consistent bedtime, reduce screen use before sleep, and avoid caffeine late in the day.'),
    ResourceEntity(id: '3', title: 'Study Stress Reset', category: 'Academic', content: 'Break tasks into smaller steps, use a timer, and alternate focused work with brief breaks.'),
  ];

  List<ResourceEntity> getResources() => _items;
  ResourceEntity getById(String id) => _items.firstWhere((e) => e.id == id);
}
''')
add('lib/features/resources/data/repositories/resource_repository_impl.dart', '''
import '../../domain/entities/resource_entity.dart';
import '../../domain/repositories/resource_repository.dart';
import '../datasources/resource_local_data_source.dart';

class ResourceRepositoryImpl implements ResourceRepository {
  final ResourceLocalDataSource local;
  ResourceRepositoryImpl(this.local);
  @override
  ResourceEntity getById(String id) => local.getById(id);
  @override
  List<ResourceEntity> getResources() => local.getResources();
}
''')
add('lib/features/resources/presentation/controllers/resource_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/resource_entity.dart';
import '../../domain/repositories/resource_repository.dart';

final resourceFilterProvider = StateProvider<String?>((ref) => null);
final resourceControllerProvider = Provider((ref) => ResourceController(sl<ResourceRepository>()));

class ResourceController {
  final ResourceRepository repository;
  ResourceController(this.repository);

  List<ResourceEntity> getResources([String? category]) {
    final items = repository.getResources();
    if (category == null || category.isEmpty) return items;
    return items.where((e) => e.category == category).toList();
  }

  ResourceEntity getById(String id) => repository.getById(id);
}
''')
add('lib/features/resources/presentation/widgets/resource_card.dart', '''
import 'package:flutter/material.dart';

import '../../domain/entities/resource_entity.dart';

class ResourceCard extends StatelessWidget {
  final ResourceEntity resource;
  final VoidCallback onTap;
  const ResourceCard({super.key, required this.resource, required this.onTap});

  @override
  Widget build(BuildContext context) => Card(child: ListTile(title: Text(resource.title), subtitle: Text(resource.category), onTap: onTap));
}
''')
add('lib/features/resources/presentation/widgets/category_chip.dart', '''
import 'package:flutter/material.dart';

class CategoryChip extends StatelessWidget {
  final String label;
  final bool selected;
  final VoidCallback onTap;
  const CategoryChip({super.key, required this.label, required this.selected, required this.onTap});

  @override
  Widget build(BuildContext context) => FilterChip(label: Text(label), selected: selected, onSelected: (_) => onTap());
}
''')
add('lib/features/resources/presentation/pages/resource_list_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../controllers/resource_controller.dart';
import '../widgets/category_chip.dart';
import '../widgets/resource_card.dart';

class ResourceListPage extends ConsumerWidget {
  const ResourceListPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final controller = ref.watch(resourceControllerProvider);
    final selected = ref.watch(resourceFilterProvider);
    final categories = ['Relaxation', 'Lifestyle', 'Academic'];
    final resources = controller.getResources(selected);
    return Scaffold(
      appBar: AppBar(title: const Text('Resources')),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(children: [
          Wrap(spacing: 8, children: [
            CategoryChip(label: 'All', selected: selected == null, onTap: () => ref.read(resourceFilterProvider.notifier).state = null),
            ...categories.map((c) => CategoryChip(label: c, selected: selected == c, onTap: () => ref.read(resourceFilterProvider.notifier).state = c)),
          ]),
          const SizedBox(height: 16),
          Expanded(child: ListView(children: resources.map((resource) => ResourceCard(resource: resource, onTap: () => context.push('/resources/detail?id=${resource.id}')).toList())),
        ]),
      ),
    );
  }
}
''')
add('lib/features/resources/presentation/pages/resource_detail_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../controllers/resource_controller.dart';

class ResourceDetailPage extends ConsumerWidget {
  final String resourceId;
  const ResourceDetailPage({super.key, required this.resourceId});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final resource = ref.watch(resourceControllerProvider).getById(resourceId);
    return Scaffold(
      appBar: AppBar(title: Text(resource.title)),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(resource.category, style: Theme.of(context).textTheme.titleMedium), const SizedBox(height: 12), Text(resource.content)]),
      ),
    );
  }
}
''')

# Emergency support
add('lib/features/emergency_support/domain/.gitkeep','')
add('lib/features/emergency_support/data/.gitkeep','')
add('lib/features/emergency_support/presentation/controllers/emergency_controller.dart', '''
import 'package:flutter_riverpod/flutter_riverpod.dart';

final emergencyControllerProvider = Provider((ref) => EmergencyController());

class EmergencyController {
  List<Map<String, String>> getHotlines() => const [
    {'name': 'Campus Support Desk', 'phone': '1900 0001'},
    {'name': 'National Emergency', 'phone': '115'},
    {'name': 'Trusted Contact Reminder', 'phone': 'Add your local contact'},
  ];
}
''')
add('lib/features/emergency_support/presentation/widgets/hotline_card.dart', '''
import 'package:flutter/material.dart';

class HotlineCard extends StatelessWidget {
  final String name;
  final String phone;
  const HotlineCard({super.key, required this.name, required this.phone});

  @override
  Widget build(BuildContext context) => Card(child: ListTile(leading: const Icon(Icons.call), title: Text(name), subtitle: Text(phone)));
}
''')
add('lib/features/emergency_support/presentation/widgets/urgent_warning_banner.dart', '''
import 'package:flutter/material.dart';

class UrgentWarningBanner extends StatelessWidget {
  const UrgentWarningBanner({super.key});

  @override
  Widget build(BuildContext context) => Card(color: Theme.of(context).colorScheme.errorContainer, child: const Padding(padding: EdgeInsets.all(16), child: Text('If you are in immediate danger or think you may harm yourself, contact emergency services or a trusted person now.')));
}
''')
add('lib/features/emergency_support/presentation/pages/emergency_support_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../controllers/emergency_controller.dart';
import '../widgets/hotline_card.dart';
import '../widgets/urgent_warning_banner.dart';

class EmergencySupportPage extends ConsumerWidget {
  const EmergencySupportPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final items = ref.watch(emergencyControllerProvider).getHotlines();
    return Scaffold(
      appBar: AppBar(title: const Text('Emergency Support')),
      body: ListView(padding: const EdgeInsets.all(16), children: [
        const UrgentWarningBanner(),
        const SizedBox(height: 12),
        ...items.map((item) => HotlineCard(name: item['name']!, phone: item['phone']!)),
      ]),
    );
  }
}
''')

# Profile pref placeholder
add('lib/features/profile_preferences/presentation/.gitkeep','')
add('lib/features/profile_preferences/domain/.gitkeep','')
add('lib/features/profile_preferences/data/.gitkeep','')

# Settings
add('lib/features/settings/domain/.gitkeep','')
add('lib/features/settings/data/.gitkeep','')
add('lib/features/settings/presentation/controllers/settings_controller.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

class SettingsState {
  final Locale locale;
  final ThemeMode themeMode;
  const SettingsState({required this.locale, required this.themeMode});

  SettingsState copyWith({Locale? locale, ThemeMode? themeMode}) => SettingsState(locale: locale ?? this.locale, themeMode: themeMode ?? this.themeMode);
}

final settingsControllerProvider = StateNotifierProvider<SettingsController, SettingsState>((ref) => SettingsController());

class SettingsController extends StateNotifier<SettingsState> {
  SettingsController() : super(const SettingsState(locale: Locale('vi'), themeMode: ThemeMode.system));

  void setLanguage(Locale locale) => state = state.copyWith(locale: locale);
  void setThemeMode(ThemeMode themeMode) => state = state.copyWith(themeMode: themeMode);
}
''')
add('lib/features/settings/presentation/widgets/privacy_tile.dart', "import 'package:flutter/material.dart';\nclass PrivacyTile extends StatelessWidget { final VoidCallback onTap; const PrivacyTile({super.key, required this.onTap}); @override Widget build(BuildContext context)=>ListTile(leading: const Icon(Icons.privacy_tip_outlined), title: const Text('Privacy settings'), onTap: onTap); }\n")
add('lib/features/settings/presentation/widgets/clear_data_tile.dart', "import 'package:flutter/material.dart';\nclass ClearDataTile extends StatelessWidget { final VoidCallback onTap; const ClearDataTile({super.key, required this.onTap}); @override Widget build(BuildContext context)=>ListTile(leading: const Icon(Icons.delete_outline), title: const Text('Clear local data'), onTap: onTap); }\n")
add('lib/features/settings/presentation/widgets/language_tile.dart', "import 'package:flutter/material.dart';\nclass LanguageTile extends StatelessWidget { final String current; final VoidCallback onTap; const LanguageTile({super.key, required this.current, required this.onTap}); @override Widget build(BuildContext context)=>ListTile(leading: const Icon(Icons.language), title: const Text('Language'), subtitle: Text(current), onTap: onTap); }\n")
add('lib/features/settings/presentation/pages/settings_page.dart', '''
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../../../core/widgets/confirmation_dialog.dart';
import '../../../auth_session/domain/usecases/clear_session.dart';
import '../controllers/settings_controller.dart';
import '../widgets/clear_data_tile.dart';
import '../widgets/language_tile.dart';
import '../widgets/privacy_tile.dart';

class SettingsPage extends ConsumerWidget {
  const SettingsPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final state = ref.watch(settingsControllerProvider);
    return Scaffold(
      appBar: AppBar(title: const Text('Settings')),
      body: ListView(children: [
        LanguageTile(
          current: state.locale.languageCode.toUpperCase(),
          onTap: () {
            final next = state.locale.languageCode == 'vi' ? const Locale('en') : const Locale('vi');
            ref.read(settingsControllerProvider.notifier).setLanguage(next);
          },
        ),
        SwitchListTile(
          title: const Text('Dark mode'),
          value: state.themeMode == ThemeMode.dark,
          onChanged: (value) => ref.read(settingsControllerProvider.notifier).setThemeMode(value ? ThemeMode.dark : ThemeMode.light),
        ),
        PrivacyTile(onTap: () => showAboutDialog(context: context, applicationName: 'TDMU Health App', children: const [Text('Anonymous session, minimal storage, crisis redirect, user-controlled local data.')])),
        ClearDataTile(onTap: () async {
          final confirmed = await showConfirmationDialog(context, title: 'Clear data', content: 'Remove local session and app data?');
          if (confirmed == true) {
            await sl<ClearSession>().call();
            ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Local session cleared.')));
          }
        }),
      ]),
    );
  }
}
''')

# tests
add('test/widget/app_smoke_test.dart', '''
import 'package:flutter_test/flutter_test.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:tdmu_health_app/app/app.dart';

void main() {
  testWidgets('app builds', (tester) async {
    await tester.pumpWidget(const ProviderScope(child: TDMUHealthApp()));
    expect(find.byType(TDMUHealthApp), findsOneWidget);
  });
}
''')
add('test/unit/wellbeing_score_test.dart', '''
import 'package:flutter_test/flutter_test.dart';
import 'package:tdmu_health_app/features/wellbeing/presentation/controllers/wellbeing_controller.dart';
import 'package:tdmu_health_app/features/wellbeing/data/datasources/wellbeing_local_data_source.dart';
import 'package:tdmu_health_app/features/wellbeing/data/repositories/wellbeing_repository_impl.dart';

void main() {
  test('wellbeing score calculation', () {
    final controller = WellbeingController(WellbeingRepositoryImpl(WellbeingLocalDataSource()));
    expect(controller.calculateScore([1, 2, 3]), 6);
  });
}
''')
add('integration_test/main_flow_test.dart', '''
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('placeholder integration test', (tester) async {
    expect(1, 1);
  });
}
''')

# Ensure exact structure placeholders exist for omitted directories
extra_dirs = [
'lib/features/home/domain','lib/features/home/data','lib/features/wellbeing/domain','lib/features/wellbeing/data',
'lib/features/resources/domain','lib/features/resources/data','lib/features/emergency_support/domain','lib/features/emergency_support/data',
'lib/features/settings/domain','lib/features/settings/data','lib/features/auth_session/data','lib/features/auth_session/presentation',
'lib/features/chat/presentation','lib/features/chat/domain','lib/features/chat/data','lib/features/mood_tracker/domain','lib/features/mood_tracker/data',
'lib/features/onboarding/domain','lib/features/onboarding/data'
]
for d in extra_dirs:
    add(f'{d}/.gitkeep', files.get(f'{d}/.gitkeep',''))

for path, content in files.items():
    full = root / path
    full.parent.mkdir(parents=True, exist_ok=True)
    full.write_text(content, encoding='utf-8')

print(f'Wrote {len(files)} files')
