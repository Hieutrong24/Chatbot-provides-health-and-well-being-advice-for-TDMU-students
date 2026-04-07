import 'package:flutter/widgets.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:go_router/go_router.dart';

import '../../features/auth_session/presentation/pages/account_sessions_page.dart';
import '../../features/auth_session/presentation/pages/change_password_page.dart';
import '../../features/auth_session/presentation/pages/forgot_password_page.dart';
import '../../features/auth_session/presentation/pages/login_page.dart';
import '../../features/auth_session/presentation/pages/register_page.dart';
import '../../features/auth_session/presentation/pages/reset_password_page.dart';
import '../../features/auth_session/presentation/pages/verify_email_page.dart';
import '../../features/chat/presentation/pages/chat_page.dart';
import '../../features/emergency_support/presentation/pages/emergency_support_page.dart';
import '../../features/home/presentation/pages/home_page.dart';
import '../../features/mood_tracker/presentation/pages/mood_checkin_page.dart';
import '../../features/mood_tracker/presentation/pages/mood_history_page.dart';
import '../../features/onboarding/presentation/pages/consent_page.dart';
import '../../features/onboarding/presentation/pages/privacy_notice_page.dart';
import '../../features/onboarding/presentation/pages/welcome_page.dart';
import '../../features/profile_preferences/presentation/pages/profile_preferences_page.dart';
import '../../features/resources/presentation/pages/resource_detail_page.dart';
import '../../features/resources/presentation/pages/resource_list_page.dart';
import '../../features/settings/presentation/pages/settings_page.dart';
import '../../features/splash/presentation/pages/splash_page.dart';
import '../../features/wellbeing/presentation/pages/wellbeing_assessment_page.dart';
import '../../features/wellbeing/presentation/pages/wellbeing_result_page.dart';
import '../navigation/main_navigation_page.dart';
import 'route_names.dart';

final _rootNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'root');
final _homeNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'home');
final _chatNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'chat');
final _moodNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'mood');
final _resourcesNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'resources');
final _settingsNavigatorKey = GlobalKey<NavigatorState>(debugLabel: 'settings');

final appRouterProvider = Provider<GoRouter>((ref) {
  return GoRouter(
    navigatorKey: _rootNavigatorKey,
    initialLocation: RouteNames.splash,
    routes: [
      GoRoute(
        path: RouteNames.splash,
        builder: (_, __) => const SplashPage(),
      ),
      GoRoute(
        path: RouteNames.welcome,
        builder: (_, __) => const WelcomePage(),
      ),
      GoRoute(
        path: RouteNames.privacy,
        builder: (_, __) => const PrivacyNoticePage(),
      ),
      GoRoute(
        path: RouteNames.consent,
        builder: (_, __) => const ConsentPage(),
      ),
      GoRoute(
        path: RouteNames.login,
        builder: (_, __) => const LoginPage(),
      ),
      GoRoute(
        path: RouteNames.register,
        builder: (_, __) => const RegisterPage(),
      ),
      GoRoute(
        path: RouteNames.forgotPassword,
        builder: (_, __) => const ForgotPasswordPage(),
      ),
      GoRoute(
        path: RouteNames.resetPassword,
        builder: (_, __) => const ResetPasswordPage(),
      ),
      GoRoute(
        path: RouteNames.profilePreferences,
        builder: (_, __) => const ProfilePreferencesPage(),
      ),
      GoRoute(
        path: RouteNames.verifyEmail,
        builder: (_, __) => const VerifyEmailPage(),
      ),
      GoRoute(
        path: RouteNames.changePassword,
        builder: (_, __) => const ChangePasswordPage(),
      ),
      GoRoute(
        path: RouteNames.accountSessions,
        builder: (_, __) => const AccountSessionsPage(),
      ),
      StatefulShellRoute.indexedStack(
        builder: (context, state, navigationShell) {
          return MainNavigationPage(navigationShell: navigationShell);
        },
        branches: [
          StatefulShellBranch(
            navigatorKey: _homeNavigatorKey,
            routes: [
              GoRoute(
                path: RouteNames.home,
                builder: (_, __) => const HomePage(),
                routes: [
                  GoRoute(
                    path: 'wellbeing',
                    builder: (_, __) => const WellbeingAssessmentPage(),
                    routes: [
                      GoRoute(
                        path: 'result',
                        builder: (_, state) => WellbeingResultPage(
                          score: (state.extra as int?) ?? 0,
                        ),
                      ),
                    ],
                  ),
                  GoRoute(
                    path: 'emergency',
                    builder: (_, __) => const EmergencySupportPage(),
                  ),
                ],
              ),
            ],
          ),
          StatefulShellBranch(
            navigatorKey: _chatNavigatorKey,
            routes: [
              GoRoute(
                path: RouteNames.chat,
                builder: (_, __) => const ChatPage(),
              ),
            ],
          ),
          StatefulShellBranch(
            navigatorKey: _moodNavigatorKey,
            routes: [
              GoRoute(
                path: RouteNames.mood,
                builder: (_, __) => const MoodCheckinPage(),
                routes: [
                  GoRoute(
                    path: 'history',
                    builder: (_, __) => const MoodHistoryPage(),
                  ),
                ],
              ),
            ],
          ),
          StatefulShellBranch(
            navigatorKey: _resourcesNavigatorKey,
            routes: [
              GoRoute(
                path: RouteNames.resources,
                builder: (_, __) => const ResourceListPage(),
                routes: [
                  GoRoute(
                    path: 'detail',
                    builder: (_, state) => ResourceDetailPage(
                      resourceId: state.uri.queryParameters['id'] ?? '1',
                    ),
                  ),
                ],
              ),
            ],
          ),
          StatefulShellBranch(
            navigatorKey: _settingsNavigatorKey,
            routes: [
              GoRoute(
                path: RouteNames.settings,
                builder: (_, __) => const SettingsPage(),
              ),
            ],
          ),
        ],
      ),
    ],
  );
});
