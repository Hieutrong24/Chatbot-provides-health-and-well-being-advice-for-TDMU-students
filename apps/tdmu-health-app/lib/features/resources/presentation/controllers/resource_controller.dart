import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/resource_entity.dart';
import '../../domain/usecases/get_resource_detail.dart';
import '../../domain/usecases/get_resources.dart';

final resourceControllerProvider = Provider(
  (ref) => ResourceController(
    getResourcesUseCase: sl<GetResources>(),
    getResourceDetailUseCase: sl<GetResourceDetail>(),
  ),
);

final resourceListProvider = FutureProvider.autoDispose<List<ResourceEntity>>((ref) async {
  return ref.read(resourceControllerProvider).loadResources();
});

final resourceDetailProvider = FutureProvider.autoDispose.family<ResourceEntity, String>((ref, resourceId) async {
  return ref.read(resourceControllerProvider).getById(resourceId);
});

class ResourceController {
  ResourceController({
    required GetResources getResourcesUseCase,
    required GetResourceDetail getResourceDetailUseCase,
  })  : _getResourcesUseCase = getResourcesUseCase,
        _getResourceDetailUseCase = getResourceDetailUseCase;

  final GetResources _getResourcesUseCase;
  final GetResourceDetail _getResourceDetailUseCase;

  Future<List<ResourceEntity>> loadResources({String? query}) {
    return _getResourcesUseCase(query: query);
  }

  Future<ResourceEntity> getById(String id) => _getResourceDetailUseCase(id);

  List<String> buildCategories(List<ResourceEntity> items) {
    final ordered = <String>{'Tất cả'};
    for (final item in items) {
      ordered.add(item.category);
    }
    return ordered.toList(growable: false);
  }
}
