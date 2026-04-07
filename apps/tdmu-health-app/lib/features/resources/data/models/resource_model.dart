import '../../domain/entities/resource_entity.dart';

class ResourceModel extends ResourceEntity {
  const ResourceModel({
    required super.id,
    required super.title,
    required super.category,
    required super.content,
    super.excerpt,
    super.tags,
    super.sourceUri,
    super.score,
  });

  factory ResourceModel.fromJson(Map<String, dynamic> json) {
    return ResourceModel(
      id: json['id']?.toString() ?? '',
      title: json['title']?.toString() ?? 'Chưa có tiêu đề',
      category: json['category']?.toString() ?? 'Tài nguyên',
      excerpt: json['excerpt']?.toString(),
      content: json['content']?.toString() ?? '',
      sourceUri: json['source_uri']?.toString() ?? json['sourceUri']?.toString(),
      score: (json['score'] as num?)?.toDouble(),
      tags: (json['tags'] as List?)?.map((item) => item.toString()).toList(growable: false) ?? const <String>[],
    );
  }
}
