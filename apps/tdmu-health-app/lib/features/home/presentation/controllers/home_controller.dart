import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/home_dashboard_entity.dart';
import '../../domain/usecases/get_home_dashboard.dart';

final homeControllerProvider = Provider(
  (ref) => HomeController(sl<GetHomeDashboard>()),
);

final homeDashboardProvider = FutureProvider.autoDispose<HomeDashboardEntity>((ref) async {
  return ref.read(homeControllerProvider).loadDashboard();
});

class HomeController {
  HomeController(this._getHomeDashboard);

  final GetHomeDashboard _getHomeDashboard;

  Future<HomeDashboardEntity> loadDashboard() => _getHomeDashboard();
}
