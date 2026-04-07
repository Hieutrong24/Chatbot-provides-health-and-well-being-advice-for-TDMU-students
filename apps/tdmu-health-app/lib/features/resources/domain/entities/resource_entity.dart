class ResourceEntity {
  const ResourceEntity({
    required this.id,
    required this.title,
    required this.category,
    required this.content,
    this.excerpt,
    this.tags = const <String>[],
    this.sourceUri,
    this.score,
  });

  final String id;
  final String title;
  final String category;
  final String content;
  final String? excerpt;
  final List<String> tags;
  final String? sourceUri;
  final double? score;

  String get preview {
    final source = (excerpt != null && excerpt!.trim().isNotEmpty) ? excerpt!.trim() : content.trim();
    return source;
  }
}
