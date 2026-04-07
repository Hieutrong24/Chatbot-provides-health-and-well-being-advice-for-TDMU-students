import '../entities/chat_feedback_entity.dart';
import '../entities/chat_message_entity.dart';
import '../entities/chat_session_entity.dart';

abstract class ChatRepository {
  Future<ChatSessionEntity> createSession();
  Future<List<ChatMessageEntity>> getHistory();
  Future<ChatMessageEntity> sendMessage(String text);
  Future<void> submitFeedback(ChatFeedbackEntity feedback);
}
