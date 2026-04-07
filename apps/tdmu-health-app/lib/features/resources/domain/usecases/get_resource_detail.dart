import '../entities/resource_entity.dart';
import '../repositories/resource_repository.dart';

class GetResourceDetail {
  const GetResourceDetail(this._repository);

  final ResourceRepository _repository;

  Future<ResourceEntity> call(String id) => _repository.getById(id);
}
