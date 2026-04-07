import '../entities/wellbeing_insight_entity.dart';
import '../entities/wellbeing_question_entity.dart';

abstract class WellbeingRepository {
  List<WellbeingQuestionEntity> getQuestions();
  Future<WellbeingInsightEntity?> getLatestInsight();
}
