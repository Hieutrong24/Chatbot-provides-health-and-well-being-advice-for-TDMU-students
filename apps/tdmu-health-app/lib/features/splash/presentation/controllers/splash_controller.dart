import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/usecases/resolve_initial_route.dart';

final splashControllerProvider = Provider(
  (ref) => SplashController(sl<ResolveInitialRoute>()),
);

class SplashController {
  SplashController(this._resolveInitialRoute);

  final ResolveInitialRoute _resolveInitialRoute;

  Future<String> resolveInitialRoute() => _resolveInitialRoute();
}
