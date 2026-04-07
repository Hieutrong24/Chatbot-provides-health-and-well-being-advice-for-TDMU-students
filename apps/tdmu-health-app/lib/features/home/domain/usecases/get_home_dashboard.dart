import '../entities/home_dashboard_entity.dart';
import '../repositories/home_repository.dart';

class GetHomeDashboard {
  const GetHomeDashboard(this._repository);

  final HomeRepository _repository;

  Future<HomeDashboardEntity> call() => _repository.getDashboard();
}
