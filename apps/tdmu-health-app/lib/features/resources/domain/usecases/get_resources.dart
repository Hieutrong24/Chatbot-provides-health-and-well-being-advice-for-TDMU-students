import '../entities/resource_entity.dart';
import '../repositories/resource_repository.dart';

class GetResources {
  const GetResources(this._repository);

  final ResourceRepository _repository;

  Future<List<ResourceEntity>> call({String? query}) {
    return _repository.getResources(query: query);
  }
}
