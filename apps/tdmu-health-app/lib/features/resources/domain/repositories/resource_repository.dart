import '../entities/resource_entity.dart';

abstract class ResourceRepository {
  Future<List<ResourceEntity>> getResources({String? query});
  Future<ResourceEntity> getById(String id);
}
