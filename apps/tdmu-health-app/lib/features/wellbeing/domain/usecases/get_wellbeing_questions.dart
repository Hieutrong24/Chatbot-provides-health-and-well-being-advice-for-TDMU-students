import '../entities/wellbeing_question_entity.dart';
import '../repositories/wellbeing_repository.dart';

class GetWellbeingQuestions {
  const GetWellbeingQuestions(this._repository);

  final WellbeingRepository _repository;

  List<WellbeingQuestionEntity> call() => _repository.getQuestions();
}
