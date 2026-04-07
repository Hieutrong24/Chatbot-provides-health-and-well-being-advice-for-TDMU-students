import '../entities/chat_feedback_entity.dart';
import '../repositories/chat_repository.dart';

class SubmitChatFeedback {
  SubmitChatFeedback(this.repository);
  final ChatRepository repository;

  Future<void> call(ChatFeedbackEntity feedback) => repository.submitFeedback(feedback);
}
