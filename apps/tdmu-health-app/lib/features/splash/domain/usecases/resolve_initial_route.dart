import '../../../../app/router/route_names.dart';
import '../../../auth_session/domain/usecases/create_anonymous_session.dart';
import '../repositories/splash_repository.dart';

class ResolveInitialRoute {
  ResolveInitialRoute(this._repository, this._createAnonymousSession);

  final SplashRepository _repository;
  final CreateAnonymousSession _createAnonymousSession;

  Future<String> call() async {
    final accepted = await _repository.hasAcceptedConsent();
    if (!accepted) {
      return RouteNames.welcome;
    }

    final hasSession = await _repository.hasStoredSession();
    if (!hasSession) {
      await _createAnonymousSession();
    }
    return RouteNames.home;
  }
}
