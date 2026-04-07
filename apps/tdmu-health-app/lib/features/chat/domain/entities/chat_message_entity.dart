class ChatMessageEntity {
  const ChatMessageEntity({
    required this.id,
    required this.text,
    required this.isUser,
    this.citations = const [],
    this.isCrisis = false,
  });

  final String id;
  final String text;
  final bool isUser;
  final List<String> citations;
  final bool isCrisis;
}
