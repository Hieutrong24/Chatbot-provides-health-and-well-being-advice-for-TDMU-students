import '../entities/wellbeing_insight_entity.dart';
import '../repositories/wellbeing_repository.dart';

class GetWellbeingInsight {
  const GetWellbeingInsight(this._repository);

  final WellbeingRepository _repository;

  Future<WellbeingInsightEntity?> call() => _repository.getLatestInsight();
}
