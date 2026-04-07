import '../../domain/entities/home_dashboard_entity.dart';
import '../../domain/repositories/home_repository.dart';
import '../datasources/home_local_data_source.dart';
import '../datasources/home_remote_data_source.dart';

class HomeRepositoryImpl implements HomeRepository {
  HomeRepositoryImpl(this._remoteDataSource, this._localDataSource);

  final HomeRemoteDataSource _remoteDataSource;
  final HomeLocalDataSource _localDataSource;

  @override
  Future<HomeDashboardEntity> getDashboard() async {
    try {
      return await _remoteDataSource.getDashboard();
    } catch (_) {
      return _localDataSource.getFallbackDashboard();
    }
  }
}
