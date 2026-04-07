import '../entities/chat_message_entity.dart';
import '../repositories/chat_repository.dart';

class SendMessage {
  SendMessage(this.repository);
  final ChatRepository repository;

  Future<ChatMessageEntity> call(String text) => repository.sendMessage(text);
}
