import 'package:get_it/get_it.dart';

import '../../app/config/app_config.dart';
import '../../features/auth_session/data/datasources/session_local_data_source.dart';
import '../../features/auth_session/data/datasources/session_remote_data_source.dart';
import '../../features/auth_session/data/repositories/session_repository_impl.dart';
import '../../features/auth_session/domain/repositories/session_repository.dart';
import '../../features/auth_session/domain/usecases/change_password.dart';
import '../../features/auth_session/domain/usecases/clear_session.dart';
import '../../features/auth_session/domain/usecases/confirm_verification.dart';
import '../../features/auth_session/domain/usecases/create_anonymous_session.dart';
import '../../features/auth_session/domain/usecases/forgot_password.dart';
import '../../features/auth_session/domain/usecases/get_account_sessions.dart';
import '../../features/auth_session/domain/usecases/load_current_user.dart';
import '../../features/auth_session/domain/usecases/login.dart';
import '../../features/auth_session/domain/usecases/register.dart';
import '../../features/auth_session/domain/usecases/reset_password.dart';
import '../../features/auth_session/domain/usecases/restore_session.dart';
import '../../features/auth_session/domain/usecases/revoke_account_session.dart';
import '../../features/auth_session/domain/usecases/revoke_other_sessions.dart';
import '../../features/auth_session/domain/usecases/send_verification_email.dart';
import '../../features/chat/data/datasources/chat_local_data_source.dart';
import '../../features/chat/data/datasources/chat_remote_data_source.dart';
import '../../features/chat/data/repositories/chat_repository_impl.dart';
import '../../features/chat/domain/repositories/chat_repository.dart';
import '../../features/emergency_support/data/datasources/emergency_local_data_source.dart';
import '../../features/emergency_support/data/repositories/emergency_repository_impl.dart';
import '../../features/emergency_support/domain/repositories/emergency_repository.dart';
import '../../features/emergency_support/domain/usecases/get_emergency_contacts.dart';
import '../../features/home/data/datasources/home_local_data_source.dart';
import '../../features/home/data/datasources/home_remote_data_source.dart';
import '../../features/home/data/repositories/home_repository_impl.dart';
import '../../features/home/domain/repositories/home_repository.dart';
import '../../features/home/domain/usecases/get_home_dashboard.dart';
import '../../features/mood_tracker/data/datasources/mood_local_data_source.dart';
import '../../features/mood_tracker/data/datasources/mood_remote_data_source.dart';
import '../../features/mood_tracker/data/repositories/mood_repository_impl.dart';
import '../../features/mood_tracker/domain/repositories/mood_repository.dart';
import '../../features/onboarding/data/datasources/onboarding_local_data_source.dart';
import '../../features/onboarding/data/datasources/onboarding_remote_data_source.dart';
import '../../features/onboarding/data/repositories/onboarding_repository_impl.dart';
import '../../features/onboarding/domain/repositories/onboarding_repository.dart';
import '../../features/onboarding/domain/usecases/get_consent_status.dart';
import '../../features/profile_preferences/data/datasources/profile_preferences_local_data_source.dart';
import '../../features/profile_preferences/data/repositories/profile_preferences_repository_impl.dart';
import '../../features/profile_preferences/domain/repositories/profile_preferences_repository.dart';
import '../../features/profile_preferences/domain/usecases/get_profile_preferences.dart';
import '../../features/profile_preferences/domain/usecases/save_profile_preferences.dart';
import '../../features/resources/data/datasources/resource_local_data_source.dart';
import '../../features/resources/data/datasources/resource_remote_data_source.dart';
import '../../features/resources/data/repositories/resource_repository_impl.dart';
import '../../features/resources/domain/repositories/resource_repository.dart';
import '../../features/resources/domain/usecases/get_resource_detail.dart';
import '../../features/resources/domain/usecases/get_resources.dart';
import '../../features/settings/data/datasources/settings_local_data_source.dart';
import '../../features/settings/data/repositories/settings_repository_impl.dart';
import '../../features/settings/domain/repositories/settings_repository.dart';
import '../../features/settings/domain/usecases/get_app_settings.dart';
import '../../features/settings/domain/usecases/set_app_language.dart';
import '../../features/settings/domain/usecases/set_theme_mode.dart';
import '../../features/splash/data/datasources/splash_local_data_source.dart';
import '../../features/splash/data/repositories/splash_repository_impl.dart';
import '../../features/splash/domain/repositories/splash_repository.dart';
import '../../features/splash/domain/usecases/resolve_initial_route.dart';
import '../../features/wellbeing/data/datasources/wellbeing_local_data_source.dart';
import '../../features/wellbeing/data/datasources/wellbeing_remote_data_source.dart';
import '../../features/wellbeing/data/repositories/wellbeing_repository_impl.dart';
import '../../features/wellbeing/domain/repositories/wellbeing_repository.dart';
import '../../features/wellbeing/domain/usecases/calculate_wellbeing_score.dart';
import '../../features/wellbeing/domain/usecases/get_wellbeing_insight.dart';
import '../../features/wellbeing/domain/usecases/get_wellbeing_questions.dart';
import '../network/dio_client.dart';
import '../storage/local_cache_service.dart';
import '../storage/secure_storage_service.dart';
import '../storage/shared_prefs_service.dart';

final sl = GetIt.instance;

Future<void> configureDependencies() async {
  if (sl.isRegistered<DioClient>()) {
    return;
  }

  sl.registerLazySingleton<SharedPrefsService>(() => SharedPrefsService());
  sl.registerLazySingleton<SecureStorageService>(() => SecureStorageService());
  sl.registerLazySingleton<LocalCacheService>(() => LocalCacheService());

  sl.registerLazySingleton<AppConfig>(() => AppConfig.fromEnv());

  sl.registerLazySingleton<DioClient>(
    () => DioClient(
      config: sl<AppConfig>(),
      secureStorageService: sl<SecureStorageService>(),
      sharedPrefsService: sl<SharedPrefsService>(),
    ),
  );

  sl.registerLazySingleton<OnboardingLocalDataSource>(() => OnboardingLocalDataSource());
  sl.registerLazySingleton<OnboardingRemoteDataSource>(
    () => OnboardingRemoteDataSource(
      dioClient: sl<DioClient>(),
      sharedPrefsService: sl<SharedPrefsService>(),
    ),
  );
  sl.registerLazySingleton<OnboardingRepository>(
    () => OnboardingRepositoryImpl(
      sl<OnboardingLocalDataSource>(),
      sl<OnboardingRemoteDataSource>(),
    ),
  );
  sl.registerLazySingleton<GetConsentStatus>(() => GetConsentStatus(sl<OnboardingRepository>()));

  sl.registerLazySingleton<SessionLocalDataSource>(() => SessionLocalDataSource());
  sl.registerLazySingleton<SessionRemoteDataSource>(
    () => SessionRemoteDataSource(dioClient: sl<DioClient>()),
  );
  sl.registerLazySingleton<SessionRepository>(
    () => SessionRepositoryImpl(
      sl<SessionLocalDataSource>(),
      sl<SessionRemoteDataSource>(),
    ),
  );
  sl.registerLazySingleton<Login>(() => Login(sl<SessionRepository>()));
  sl.registerLazySingleton<Register>(() => Register(sl<SessionRepository>()));
  sl.registerLazySingleton<RestoreSession>(() => RestoreSession(sl<SessionRepository>()));
  sl.registerLazySingleton<ClearSession>(() => ClearSession(sl<SessionRepository>()));
  sl.registerLazySingleton<CreateAnonymousSession>(() => CreateAnonymousSession(sl<SessionRepository>()));
  sl.registerLazySingleton<ForgotPassword>(() => ForgotPassword(sl<SessionRepository>()));
  sl.registerLazySingleton<ResetPassword>(() => ResetPassword(sl<SessionRepository>()));
  sl.registerLazySingleton<ChangePassword>(() => ChangePassword(sl<SessionRepository>()));
  sl.registerLazySingleton<SendVerificationEmail>(() => SendVerificationEmail(sl<SessionRepository>()));
  sl.registerLazySingleton<ConfirmVerification>(() => ConfirmVerification(sl<SessionRepository>()));
  sl.registerLazySingleton<GetAccountSessions>(() => GetAccountSessions(sl<SessionRepository>()));
  sl.registerLazySingleton<RevokeAccountSession>(() => RevokeAccountSession(sl<SessionRepository>()));
  sl.registerLazySingleton<RevokeOtherSessions>(() => RevokeOtherSessions(sl<SessionRepository>()));
  sl.registerLazySingleton<LoadCurrentUser>(() => LoadCurrentUser(sl<SessionRepository>()));

  sl.registerLazySingleton<ChatLocalDataSource>(() => ChatLocalDataSource());
  sl.registerLazySingleton<ChatRemoteDataSource>(
    () => ChatRemoteDataSource(
      dioClient: sl<DioClient>(),
      sharedPrefsService: sl<SharedPrefsService>(),
      localCacheService: sl<LocalCacheService>(),
    ),
  );
  sl.registerLazySingleton<ChatRepository>(
    () => ChatRepositoryImpl(
      sl<ChatLocalDataSource>(),
      sl<ChatRemoteDataSource>(),
    ),
  );

  sl.registerLazySingleton<MoodLocalDataSource>(() => MoodLocalDataSource());
  sl.registerLazySingleton<MoodRemoteDataSource>(
    () => MoodRemoteDataSource(dioClient: sl<DioClient>()),
  );
  sl.registerLazySingleton<MoodRepository>(
    () => MoodRepositoryImpl(
      sl<MoodLocalDataSource>(),
      sl<MoodRemoteDataSource>(),
    ),
  );

  sl.registerLazySingleton<WellbeingLocalDataSource>(() => WellbeingLocalDataSource());
  sl.registerLazySingleton<WellbeingRemoteDataSource>(
    () => WellbeingRemoteDataSource(dioClient: sl<DioClient>()),
  );
  sl.registerLazySingleton<WellbeingRepository>(
    () => WellbeingRepositoryImpl(
      sl<WellbeingLocalDataSource>(),
      sl<WellbeingRemoteDataSource>(),
    ),
  );
  sl.registerLazySingleton<GetWellbeingQuestions>(() => GetWellbeingQuestions(sl<WellbeingRepository>()));
  sl.registerLazySingleton<GetWellbeingInsight>(() => GetWellbeingInsight(sl<WellbeingRepository>()));
  sl.registerLazySingleton<CalculateWellbeingScore>(() => const CalculateWellbeingScore());

  sl.registerLazySingleton<ResourceLocalDataSource>(() => ResourceLocalDataSource());
  sl.registerLazySingleton<ResourceRemoteDataSource>(
    () => ResourceRemoteDataSource(dioClient: sl<DioClient>()),
  );
  sl.registerLazySingleton<ResourceRepository>(
    () => ResourceRepositoryImpl(
      sl<ResourceLocalDataSource>(),
      sl<ResourceRemoteDataSource>(),
    ),
  );
  sl.registerLazySingleton<GetResources>(() => GetResources(sl<ResourceRepository>()));
  sl.registerLazySingleton<GetResourceDetail>(() => GetResourceDetail(sl<ResourceRepository>()));

  sl.registerLazySingleton<EmergencyLocalDataSource>(() => EmergencyLocalDataSource());
  sl.registerLazySingleton<EmergencyRepository>(
    () => EmergencyRepositoryImpl(sl<EmergencyLocalDataSource>()),
  );
  sl.registerLazySingleton<GetEmergencyContacts>(() => GetEmergencyContacts(sl<EmergencyRepository>()));

  sl.registerLazySingleton<HomeLocalDataSource>(() => HomeLocalDataSource());
  sl.registerLazySingleton<HomeRemoteDataSource>(() => HomeRemoteDataSource(dioClient: sl<DioClient>()));
  sl.registerLazySingleton<HomeRepository>(
    () => HomeRepositoryImpl(
      sl<HomeRemoteDataSource>(),
      sl<HomeLocalDataSource>(),
    ),
  );
  sl.registerLazySingleton<GetHomeDashboard>(() => GetHomeDashboard(sl<HomeRepository>()));

  sl.registerLazySingleton<SettingsLocalDataSource>(() => SettingsLocalDataSource());
  sl.registerLazySingleton<SettingsRepository>(
    () => SettingsRepositoryImpl(sl<SettingsLocalDataSource>()),
  );
  sl.registerLazySingleton<GetAppSettings>(() => GetAppSettings(sl<SettingsRepository>()));
  sl.registerLazySingleton<SetAppLanguage>(() => SetAppLanguage(sl<SettingsRepository>()));
  sl.registerLazySingleton<SetThemeMode>(() => SetThemeMode(sl<SettingsRepository>()));

  sl.registerLazySingleton<ProfilePreferencesLocalDataSource>(() => ProfilePreferencesLocalDataSource());
  sl.registerLazySingleton<ProfilePreferencesRepository>(
    () => ProfilePreferencesRepositoryImpl(sl<ProfilePreferencesLocalDataSource>()),
  );
  sl.registerLazySingleton<GetProfilePreferences>(() => GetProfilePreferences(sl<ProfilePreferencesRepository>()));
  sl.registerLazySingleton<SaveProfilePreferences>(() => SaveProfilePreferences(sl<ProfilePreferencesRepository>()));

  sl.registerLazySingleton<SplashLocalDataSource>(() => SplashLocalDataSource());
  sl.registerLazySingleton<SplashRepository>(() => SplashRepositoryImpl(sl<SplashLocalDataSource>()));
  sl.registerLazySingleton<ResolveInitialRoute>(
    () => ResolveInitialRoute(
      sl<SplashRepository>(),
      sl<CreateAnonymousSession>(),
    ),
  );
}
