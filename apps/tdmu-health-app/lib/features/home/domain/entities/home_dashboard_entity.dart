class HomeDashboardEntity {
  const HomeDashboardEntity({
    required this.summary,
    required this.status,
    required this.riskLevel,
    required this.score,
    required this.recommendations,
  });

  final String summary;
  final String status;
  final String riskLevel;
  final double score;
  final List<String> recommendations;
}
