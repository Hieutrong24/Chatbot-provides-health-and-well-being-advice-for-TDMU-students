import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../../core/di/injector.dart';
import '../../domain/entities/wellbeing_insight_entity.dart';
import '../../domain/entities/wellbeing_question_entity.dart';
import '../../domain/usecases/calculate_wellbeing_score.dart';
import '../../domain/usecases/get_wellbeing_insight.dart';
import '../../domain/usecases/get_wellbeing_questions.dart';

final wellbeingControllerProvider = Provider(
  (ref) => WellbeingController(
    getQuestionsUseCase: sl<GetWellbeingQuestions>(),
    calculateScoreUseCase: sl<CalculateWellbeingScore>(),
  ),
);

final wellbeingInsightProvider = FutureProvider.autoDispose<WellbeingInsightEntity?>((ref) async {
  return sl<GetWellbeingInsight>()();
});

class WellbeingController {
  WellbeingController({
    required GetWellbeingQuestions getQuestionsUseCase,
    required CalculateWellbeingScore calculateScoreUseCase,
  })  : _getQuestionsUseCase = getQuestionsUseCase,
        _calculateScoreUseCase = calculateScoreUseCase;

  final GetWellbeingQuestions _getQuestionsUseCase;
  final CalculateWellbeingScore _calculateScoreUseCase;

  List<WellbeingQuestionEntity> get questions => _getQuestionsUseCase();

  int calculateScore(List<int> answers) => _calculateScoreUseCase(answers);

  String levelForScore(int score) {
    if (score <= 3) {
      return 'Thấp';
    }
    if (score <= 7) {
      return 'Trung bình';
    }
    return 'Cao';
  }

  List<String> recommendForScore(int score) {
    if (score <= 3) {
      return const [
        'Duy trì nhịp nghỉ ngơi, ăn uống và vận động nhẹ mỗi ngày.',
        'Tiếp tục check-in cảm xúc định kỳ để quan sát sự ổn định của bản thân.',
      ];
    }
    if (score <= 7) {
      return const [
        'Thử bài tập thở chậm hoặc đi bộ ngắn để hạ nhịp căng thẳng.',
        'Chia nhỏ công việc, ngủ đủ giấc và hạn chế ôm nhiều việc cùng lúc.',
      ];
    }
    return const [
      'Ưu tiên tìm người tin cậy hoặc chuyên gia hỗ trợ nếu cảm thấy quá tải kéo dài.',
      'Sử dụng mục hỗ trợ khẩn cấp khi bạn thấy không còn an toàn hoặc khó kiểm soát cảm xúc.',
    ];
  }
}
