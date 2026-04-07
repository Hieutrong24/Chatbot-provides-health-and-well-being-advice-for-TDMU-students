import '../../domain/entities/wellbeing_question_entity.dart';

class WellbeingLocalDataSource {
  List<WellbeingQuestionEntity> getQuestions() => const [
        WellbeingQuestionEntity(id: 'q1', question: 'Trong tuần qua, bạn có thường cảm thấy quá tải vì học tập không?'),
        WellbeingQuestionEntity(id: 'q2', question: 'Bạn có gặp khó khăn trong giấc ngủ hoặc nghỉ ngơi?'),
        WellbeingQuestionEntity(id: 'q3', question: 'Bạn có thấy mình thiếu động lực trong sinh hoạt hằng ngày?'),
        WellbeingQuestionEntity(id: 'q4', question: 'Bạn có duy trì được nhịp sinh hoạt tương đối ổn định không?'),
      ];
}
