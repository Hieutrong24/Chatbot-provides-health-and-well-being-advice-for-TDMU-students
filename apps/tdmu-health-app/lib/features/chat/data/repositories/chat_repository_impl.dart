import '../../domain/entities/chat_feedback_entity.dart';
import '../../domain/entities/chat_message_entity.dart';
import '../../domain/entities/chat_session_entity.dart';
import '../../domain/repositories/chat_repository.dart';
import '../datasources/chat_local_data_source.dart';
import '../datasources/chat_remote_data_source.dart';

class ChatRepositoryImpl implements ChatRepository {
  ChatRepositoryImpl(this.local, this.remote);

  final ChatLocalDataSource local;
  final ChatRemoteDataSource remote;

  @override
  Future<ChatSessionEntity> createSession() => remote.createSession();

  @override
  Future<List<ChatMessageEntity>> getHistory() => local.getMessages();

  @override
  Future<ChatMessageEntity> sendMessage(String text) async {
    final userMessage = ChatMessageEntity(id: DateTime.now().microsecondsSinceEpoch.toString(), text: text, isUser: true);
    await local.addMessage(userMessage);
    final reply = await remote.ask(text);
    await local.addMessage(reply);
    return reply;
  }

  @override
  Future<void> submitFeedback(ChatFeedbackEntity feedback) =>
      remote.submitFeedback(feedback.messageId, feedback.isHelpful);
}
