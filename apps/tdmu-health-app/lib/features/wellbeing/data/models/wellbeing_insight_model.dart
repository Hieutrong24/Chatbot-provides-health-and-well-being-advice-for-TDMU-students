import '../../domain/entities/wellbeing_insight_entity.dart';

class WellbeingInsightModel extends WellbeingInsightEntity {
  const WellbeingInsightModel({
    required super.score,
    required super.label,
    required super.status,
    required super.riskLevel,
    required super.recommendations,
  });

  factory WellbeingInsightModel.fromJson(Map<String, dynamic> json) {
    return WellbeingInsightModel(
      score: (json['wellbeing_score'] as num?)?.toDouble() ?? 0,
      label: json['wellbeing_label']?.toString() ?? 'unknown',
      status: json['wellbeing_status']?.toString() ?? 'unknown',
      riskLevel: json['risk_level']?.toString() ?? 'none',
      recommendations: (json['recommendations'] as List?)
              ?.map((item) => item.toString())
              .where((item) => item.trim().isNotEmpty)
              .toList(growable: false) ??
          const <String>[],
    );
  }
}
