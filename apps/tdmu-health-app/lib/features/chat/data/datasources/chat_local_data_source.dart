import '../../domain/entities/chat_message_entity.dart';

class ChatLocalDataSource {
  final List<ChatMessageEntity> _messages = const [
    ChatMessageEntity(
      id: 'welcome',
      text: 'Chào bạn, mình là TDMU Care. Mình có thể giúp gì cho bạn!',
      isUser: false,
      citations: ['Nguồn: Quy định sử dụng nội bộ của ứng dụng'],
    ),
  ].toList();

  Future<List<ChatMessageEntity>> getMessages() async => List.unmodifiable(_messages);

  Future<void> addMessage(ChatMessageEntity message) async {
    _messages.add(message);
  }
}
