import '../entities/chat_session_entity.dart';
import '../repositories/chat_repository.dart';

class CreateChatSession {
  CreateChatSession(this.repository);
  final ChatRepository repository;

  Future<ChatSessionEntity> call() => repository.createSession();
}
