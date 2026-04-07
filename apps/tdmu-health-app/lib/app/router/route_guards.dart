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
