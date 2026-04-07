import '../../domain/entities/resource_entity.dart';
import '../../domain/repositories/resource_repository.dart';
import '../datasources/resource_local_data_source.dart';
import '../datasources/resource_remote_data_source.dart';

class ResourceRepositoryImpl implements ResourceRepository {
  ResourceRepositoryImpl(this._localDataSource, this._remoteDataSource);

  final ResourceLocalDataSource _localDataSource;
  final ResourceRemoteDataSource _remoteDataSource;

  @override
  Future<ResourceEntity> getById(String id) async {
    try {
      return await _remoteDataSource.getById(id);
    } catch (_) {
      return _localDataSource.getById(id);
    }
  }

  @override
  Future<List<ResourceEntity>> getResources({String? query}) async {
    try {
      final remote = await _remoteDataSource.getResources(query: query);
      if (remote.isNotEmpty) {
        return remote;
      }
    } catch (_) {}
    return _localDataSource.getResources();
  }
}
