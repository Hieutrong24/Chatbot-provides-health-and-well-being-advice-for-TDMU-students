class WellbeingInsightEntity {
  const WellbeingInsightEntity({
    required this.score,
    required this.label,
    required this.status,
    required this.riskLevel,
    required this.recommendations,
  });

  final double score;
  final String label;
  final String status;
  final String riskLevel;
  final List<String> recommendations;
}
