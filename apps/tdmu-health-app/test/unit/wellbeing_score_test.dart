import 'package:flutter_test/flutter_test.dart';
import 'package:tdmu_health_app/features/wellbeing/domain/entities/wellbeing_insight_entity.dart';
import 'package:tdmu_health_app/features/wellbeing/domain/entities/wellbeing_question_entity.dart';
import 'package:tdmu_health_app/features/wellbeing/domain/repositories/wellbeing_repository.dart';
import 'package:tdmu_health_app/features/wellbeing/domain/usecases/calculate_wellbeing_score.dart';
import 'package:tdmu_health_app/features/wellbeing/domain/usecases/get_wellbeing_questions.dart';
import 'package:tdmu_health_app/features/wellbeing/presentation/controllers/wellbeing_controller.dart';

class _FakeWellbeingRepository implements WellbeingRepository {
  @override
  List<WellbeingQuestionEntity> getQuestions() => const [
    WellbeingQuestionEntity(id: 'q1', question: 'Q1'),
    WellbeingQuestionEntity(id: 'q2', question: 'Q2'),
  ];

  @override
  Future<WellbeingInsightEntity?> getLatestInsight() async => null;
}

void main() {
  test('wellbeing score calculation', () {
    final repository = _FakeWellbeingRepository();

    final controller = WellbeingController(
      getQuestionsUseCase: GetWellbeingQuestions(repository),
      calculateScoreUseCase: const CalculateWellbeingScore(),
    );

    expect(controller.calculateScore([1, 2, 3]), 6);
  });
}